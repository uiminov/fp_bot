import os
import re
import asyncio
import logging
from typing import Optional
from pathlib import Path

from playwright.async_api import async_playwright, Browser, Page, BrowserContext

from config import Config

logger = logging.getLogger(__name__)

# Директория для временных файлов
DOWNLOAD_DIR = Path("downloads")
DOWNLOAD_DIR.mkdir(exist_ok=True)


class FreepikScraper:
    """Сервис для скачивания файлов с Freepik через Playwright"""
    
    def __init__(self):
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self._lock = asyncio.Lock()
    
    async def init_browser(self):
        """Инициализация браузера"""
        if self.browser is None:
            playwright = await async_playwright().start()
            self.browser = await playwright.chromium.launch(
                headless=True,
                args=[
                    "--no-sandbox",
                    "--disable-setuid-sandbox",
                    "--disable-dev-shm-usage",
                    "--disable-gpu"
                ]
            )
            logger.info("Browser initialized")
    
    async def _create_context_with_cookies(self) -> BrowserContext:
        """Создание контекста браузера с куками Freepik"""
        cookies = Config.get_freepik_cookies()
        
        context = await self.browser.new_context(
            viewport={"width": 1920, "height": 1080},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        
        if cookies:
            await context.add_cookies(cookies)
            logger.info(f"Added {len(cookies)} cookies to context")
        
        return context
    
    async def download_file(self, freepik_url: str) -> Optional[str]:
        """
        Скачивание файла с Freepik
        
        Args:
            freepik_url: URL страницы с файлом на Freepik
            
        Returns:
            Путь к скачанному файлу или None при ошибке
        """
        async with self._lock:  # Один запрос за раз
            try:
                await self.init_browser()
                context = await self._create_context_with_cookies()
                page = await context.new_page()
                
                try:
                    # Переходим на страницу
                    logger.info(f"Navigating to: {freepik_url}")
                    await page.goto(freepik_url, wait_until="networkidle", timeout=30000)
                    
                    # Ждем загрузки страницы
                    await asyncio.sleep(2)
                    
                    # Ищем кнопку скачивания
                    download_button = await self._find_download_button(page)
                    
                    if not download_button:
                        logger.error("Download button not found")
                        return None
                    
                    # Настраиваем перехват скачивания
                    async with page.expect_download(timeout=60000) as download_info:
                        await download_button.click()
                    
                    download = await download_info.value
                    
                    # Сохраняем файл
                    filename = download.suggested_filename
                    filepath = DOWNLOAD_DIR / filename
                    await download.save_as(filepath)
                    
                    logger.info(f"File downloaded: {filepath}")
                    return str(filepath)
                    
                finally:
                    await page.close()
                    await context.close()
                    
            except Exception as e:
                logger.error(f"Error downloading file: {e}")
                return None
    
    async def _find_download_button(self, page: Page):
        """Поиск кнопки скачивания на странице"""
        # Различные селекторы для кнопки скачивания на Freepik
        selectors = [
            'button[data-cy="download-button"]',
            'a[data-cy="download-button"]',
            'button:has-text("Download")',
            'a:has-text("Download")',
            '[class*="download"] button',
            '[class*="download"] a',
            'button:has-text("Descargar")',
            'button:has-text("Скачать")',
            # Premium download button
            '[data-testid="download-button"]',
            '.showcase__button--download',
            'button[class*="ButtonDownload"]',
        ]
        
        for selector in selectors:
            try:
                button = await page.wait_for_selector(selector, timeout=5000)
                if button:
                    is_visible = await button.is_visible()
                    if is_visible:
                        logger.info(f"Found download button with selector: {selector}")
                        return button
            except:
                continue
        
        return None
    
    async def close(self):
        """Закрытие браузера"""
        if self.browser:
            await self.browser.close()
            self.browser = None
            logger.info("Browser closed")


# Глобальный экземпляр скрапера
scraper = FreepikScraper()


async def download_from_freepik(url: str) -> Optional[str]:
    """
    Публичная функция для скачивания файла с Freepik
    
    Args:
        url: URL страницы Freepik
        
    Returns:
        Путь к скачанному файлу или None
    """
    return await scraper.download_file(url)


def is_valid_freepik_url(url: str) -> bool:
    """Проверка валидности URL Freepik"""
    freepik_patterns = [
        r'^https?://(www\.)?freepik\.com/',
        r'^https?://(www\.)?freepik\.es/',
        r'^https?://ru\.freepik\.com/',
    ]
    
    for pattern in freepik_patterns:
        if re.match(pattern, url):
            return True
    
    return False


def cleanup_downloads():
    """Очистка директории загрузок"""
    for file in DOWNLOAD_DIR.iterdir():
        try:
            file.unlink()
        except Exception as e:
            logger.error(f"Error deleting file {file}: {e}")
