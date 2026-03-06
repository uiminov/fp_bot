import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import Config
from database.db import init_db
from middlewares import LanguageMiddleware
from handlers import (
    start_router,
    download_router,
    subscription_router,
    payment_router
)
from services import scraper

# Настройка логирования
logging.basicConfig(
    level=logging.WARNING,  # Только предупреждения и ошибки
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

# Наш логгер оставляем на INFO
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


async def on_startup(bot: Bot):
    """Действия при запуске бота"""
    logger.info("Starting bot...")
    
    # Инициализация базы данных
    await init_db()
    logger.info("Database initialized")
    
    # Получаем информацию о боте
    bot_info = await bot.get_me()
    logger.info(f"Bot started: @{bot_info.username}")


async def on_shutdown(bot: Bot):
    """Действия при остановке бота"""
    logger.info("Shutting down bot...")
    
    # Закрываем браузер Playwright
    await scraper.close()
    logger.info("Browser closed")
    
    # Закрываем сессию бота
    await bot.session.close()
    logger.info("Bot session closed")


async def main():
    """Главная функция запуска бота"""
    # Проверяем наличие токена
    if not Config.BOT_TOKEN:
        logger.error("BOT_TOKEN is not set!")
        sys.exit(1)
    
    if not Config.DATABASE_URL:
        logger.error("DATABASE_URL is not set!")
        sys.exit(1)
    
    # Создаем бота с настройками по умолчанию
    bot = Bot(
        token=Config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    # Создаем диспетчер
    dp = Dispatcher()
    
    # Регистрируем глобальный middleware для языка
    dp.message.middleware(LanguageMiddleware())
    dp.callback_query.middleware(LanguageMiddleware())
    
    # Регистрируем роутеры
    # Важно: payment_router должен быть перед другими для обработки pre_checkout_query
    dp.include_router(payment_router)
    dp.include_router(start_router)
    dp.include_router(subscription_router)
    dp.include_router(download_router)  # Должен быть последним (обрабатывает ссылки)
    
    # Регистрируем события startup/shutdown
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    # Запускаем polling
    try:
        logger.info("Starting polling...")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await on_shutdown(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)
