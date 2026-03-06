import os
import logging
from pathlib import Path

from aiogram import Router, F, Bot
from aiogram.types import Message, FSInputFile

from database import get_async_session
from database.models import User, decrement_free_downloads, increment_daily_downloads
from locales import get_text
from keyboards import get_limit_reached_keyboard, get_main_menu_keyboard
from services import download_from_freepik, is_valid_freepik_url
from middlewares import LimitsMiddleware
from config import TARIFFS

logger = logging.getLogger(__name__)

router = Router(name="download")

# Применяем middleware проверки лимитов только к этому роутеру
router.message.middleware(LimitsMiddleware())


@router.message(F.text.startswith("http"))
async def handle_freepik_link(message: Message, db_user: User, lang: str, bot: Bot):
    """Обработка ссылки на Freepik"""
    url = message.text.strip()
    
    # Проверяем валидность URL
    if not is_valid_freepik_url(url):
        await message.answer(
            get_text("invalid_link", lang),
            parse_mode="HTML"
        )
        return
    
    # Отправляем сообщение о начале скачивания
    status_message = await message.answer(
        get_text("downloading", lang),
        parse_mode="HTML"
    )
    
    try:
        # Скачиваем файл
        filepath = await download_from_freepik(url)
        
        if filepath is None:
            await status_message.edit_text(
                get_text("download_error", lang),
                parse_mode="HTML"
            )
            return
        
        # Обновляем счетчики скачиваний
        async_session = get_async_session()
        async with async_session() as session:
            if db_user.has_active_subscription():
                # Увеличиваем счетчик дневных скачиваний
                await increment_daily_downloads(session, db_user.user_id)
                remaining = await _get_remaining_downloads(db_user)
            else:
                # Уменьшаем бесплатные скачивания
                user = await decrement_free_downloads(session, db_user.user_id)
                remaining = user.free_downloads_left if user else 0
        
        # Отправляем файл пользователю
        file = FSInputFile(filepath)
        await message.answer_document(
            document=file,
            caption=get_text("download_success", lang, remaining=remaining),
            parse_mode="HTML"
        )
        
        # Удаляем статусное сообщение
        await status_message.delete()
        
        # Удаляем временный файл
        try:
            os.remove(filepath)
        except Exception as e:
            logger.error(f"Error removing file: {e}")
        
        # Если бесплатные скачивания закончились, предлагаем тарифы
        if not db_user.has_active_subscription() and remaining == 0:
            await message.answer(
                get_text("limit_reached", lang),
                reply_markup=get_limit_reached_keyboard(lang),
                parse_mode="HTML"
            )
            
    except Exception as e:
        logger.error(f"Error in download handler: {e}")
        await status_message.edit_text(
            get_text("download_error", lang),
            parse_mode="HTML"
        )


async def _get_remaining_downloads(user: User) -> str:
    """Получение оставшегося количества скачиваний"""
    if user.has_active_subscription():
        tariff = TARIFFS.get(user.subscription_type, {})
        daily_limit = tariff.get("daily_limit", 0)
        
        if daily_limit == -1:
            return "∞"
        
        user.reset_daily_downloads_if_needed()
        return str(daily_limit - user.daily_downloads - 1)  # -1 потому что ещё не обновлено
    
    return str(user.free_downloads_left)
