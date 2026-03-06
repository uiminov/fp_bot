from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command

from database.models import User
from locales import get_text, get_subscription_name
from keyboards import (
    get_tariffs_keyboard,
    get_tariff_detail_keyboard,
    get_back_keyboard,
    get_profile_keyboard
)
from config import TARIFFS

router = Router(name="subscription")


@router.message(Command("tariffs"))
async def cmd_tariffs(message: Message, lang: str):
    """Команда показа тарифов"""
    await message.answer(
        get_text("tariffs_title", lang),
        reply_markup=get_tariffs_keyboard(lang),
        parse_mode="HTML"
    )


@router.callback_query(F.data == "tariffs")
async def callback_tariffs(callback: CallbackQuery, lang: str):
    """Показ списка тарифов"""
    await callback.message.edit_text(
        get_text("tariffs_title", lang),
        reply_markup=get_tariffs_keyboard(lang),
        parse_mode="HTML"
    )


@router.callback_query(F.data.startswith("tariff:"))
async def callback_tariff_detail(callback: CallbackQuery, lang: str):
    """Показ деталей тарифа"""
    tariff_key = callback.data.split(":")[1]
    
    if tariff_key not in TARIFFS:
        await callback.answer("Tariff not found", show_alert=True)
        return
    
    tariff = TARIFFS[tariff_key]
    
    # Формируем лимит
    if tariff["daily_limit"] == -1:
        limit_text = get_text("unlimited", lang)
    else:
        limit_text = get_text("downloads_per_day", lang, count=tariff["daily_limit"])
    
    text = get_text(
        "tariff_info",
        lang,
        name=tariff["name"][lang],
        price_uzs=tariff["price_uzs"],
        limit=limit_text
    )
    
    await callback.message.edit_text(
        text,
        reply_markup=get_tariff_detail_keyboard(tariff_key, lang),
        parse_mode="HTML"
    )


@router.message(Command("profile"))
async def cmd_profile(message: Message, db_user: User, lang: str):
    """Команда показа профиля"""
    await show_profile(message, db_user, lang)


@router.callback_query(F.data == "profile")
async def callback_profile(callback: CallbackQuery, db_user: User, lang: str):
    """Показ профиля"""
    await show_profile(callback.message, db_user, lang, edit=True)


async def show_profile(message: Message, db_user: User, lang: str, edit: bool = False):
    """Показ профиля пользователя"""
    # Название подписки
    subscription_name = get_subscription_name(db_user.subscription_type, lang)
    
    # Дата окончания подписки
    if db_user.subscription_expiry and db_user.has_active_subscription():
        expiry = db_user.subscription_expiry.strftime("%d.%m.%Y")
    else:
        expiry = "-"
    
    # Дневной лимит
    if db_user.has_active_subscription():
        tariff = TARIFFS.get(db_user.subscription_type, {})
        daily_limit = tariff.get("daily_limit", 0)
        if daily_limit == -1:
            daily_limit_text = get_text("unlimited", lang)
        else:
            daily_limit_text = str(daily_limit)
    else:
        daily_limit_text = "-"
    
    text = get_text(
        "profile",
        lang,
        user_id=db_user.user_id,
        subscription=subscription_name,
        expiry=expiry,
        free_left=db_user.free_downloads_left,
        daily_downloads=db_user.daily_downloads,
        daily_limit=daily_limit_text
    )
    
    if edit:
        await message.edit_text(
            text,
            reply_markup=get_profile_keyboard(lang),
            parse_mode="HTML"
        )
    else:
        await message.answer(
            text,
            reply_markup=get_profile_keyboard(lang),
            parse_mode="HTML"
        )
