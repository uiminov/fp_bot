from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.exceptions import TelegramBadRequest

from database import get_async_session
from database.models import User, update_user_language, get_user
from locales import get_text, get_subscription_name
from keyboards import (
    get_language_keyboard,
    get_main_menu_keyboard,
    get_back_keyboard
)
from config import TARIFFS

router = Router(name="start")


@router.message(Command("start"))
async def cmd_start(message: Message, db_user: User, lang: str):
    """Обработка команды /start"""
    # Показываем приветствие с выбором языка для новых пользователей
    await message.answer(
        get_text("choose_language", lang),
        reply_markup=get_language_keyboard()
    )


@router.callback_query(F.data.startswith("lang:"))
async def callback_language(callback: CallbackQuery, db_user: User):
    """Обработка выбора языка"""
    lang = callback.data.split(":")[1]
    
    # Обновляем язык в БД
    async_session = get_async_session()
    async with async_session() as session:
        await update_user_language(session, db_user.user_id, lang)
    
    try:
        await callback.answer(get_text("language_changed", lang))
    except TelegramBadRequest:
        # Игнорируем ошибку, если callback устарел
        pass
    
    # Показываем главное меню
    await show_main_menu(callback.message, db_user, lang)


@router.callback_query(F.data == "change_language")
async def callback_change_language(callback: CallbackQuery, lang: str):
    """Показ выбора языка"""
    await callback.message.edit_text(
        get_text("choose_language", lang),
        reply_markup=get_language_keyboard()
    )


@router.callback_query(F.data == "back_to_menu")
async def callback_back_to_menu(callback: CallbackQuery, db_user: User, lang: str):
    """Возврат в главное меню"""
    await show_main_menu(callback.message, db_user, lang, edit=True)


@router.message(Command("language"))
async def cmd_language(message: Message, lang: str):
    """Команда смены языка"""
    await message.answer(
        get_text("choose_language", lang),
        reply_markup=get_language_keyboard()
    )


@router.callback_query(F.data == "help")
async def callback_help(callback: CallbackQuery, lang: str):
    """Показ помощи"""
    await callback.message.edit_text(
        get_text("help", lang),
        reply_markup=get_back_keyboard(lang),
        parse_mode="HTML"
    )


@router.message(Command("help"))
async def cmd_help(message: Message, lang: str):
    """Команда помощи"""
    await message.answer(
        get_text("help", lang),
        reply_markup=get_back_keyboard(lang),
        parse_mode="HTML"
    )


async def show_main_menu(message: Message, db_user: User, lang: str, edit: bool = False):
    """Показ главного меню"""
    # Получаем информацию о подписке
    subscription_name = get_subscription_name(db_user.subscription_type, lang)
    
    # Рассчитываем оставшиеся скачивания
    if db_user.has_active_subscription():
        tariff = TARIFFS.get(db_user.subscription_type, {})
        daily_limit = tariff.get("daily_limit", 0)
        
        if daily_limit == -1:
            downloads_left = "∞"
        else:
            db_user.reset_daily_downloads_if_needed()
            downloads_left = daily_limit - db_user.daily_downloads
    else:
        downloads_left = db_user.free_downloads_left
    
    text = get_text(
        "main_menu",
        lang,
        subscription=subscription_name,
        downloads_left=downloads_left
    )
    
    if edit:
        await message.edit_text(
            text,
            reply_markup=get_main_menu_keyboard(lang),
            parse_mode="HTML"
        )
    else:
        await message.answer(
            text,
            reply_markup=get_main_menu_keyboard(lang),
            parse_mode="HTML"
        )
