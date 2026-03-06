from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from locales import get_text, LANGUAGE_NAMES
from config import TARIFFS


def get_language_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура выбора языка"""
    builder = InlineKeyboardBuilder()
    
    for lang_code, lang_name in LANGUAGE_NAMES.items():
        builder.button(
            text=lang_name,
            callback_data=f"lang:{lang_code}"
        )
    
    builder.adjust(3)
    return builder.as_markup()


def get_main_menu_keyboard(lang: str = "ru") -> InlineKeyboardMarkup:
    """Главное меню"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text=get_text("btn_tariffs", lang),
        callback_data="tariffs"
    )
    builder.button(
        text=get_text("btn_profile", lang),
        callback_data="profile"
    )
    builder.button(
        text=get_text("btn_language", lang),
        callback_data="change_language"
    )
    builder.button(
        text=get_text("btn_help", lang),
        callback_data="help"
    )
    
    builder.adjust(2, 2)
    return builder.as_markup()


def get_tariffs_keyboard(lang: str = "ru") -> InlineKeyboardMarkup:
    """Клавиатура с тарифами"""
    builder = InlineKeyboardBuilder()
    
    for tariff_key, tariff_data in TARIFFS.items():
        name = tariff_data["name"][lang]
        price = tariff_data["price_uzs"]
        builder.button(
            text=f"{name} - {price:,} сум",
            callback_data=f"tariff:{tariff_key}"
        )
    
    builder.button(
        text=get_text("btn_back", lang),
        callback_data="back_to_menu"
    )
    
    builder.adjust(1)
    return builder.as_markup()


def get_tariff_detail_keyboard(tariff_key: str, lang: str = "ru") -> InlineKeyboardMarkup:
    """Клавиатура деталей тарифа с кнопкой покупки"""
    builder = InlineKeyboardBuilder()
    
    tariff = TARIFFS[tariff_key]
    builder.button(
        text=f"▪️ {get_text('btn_buy', lang)}",
        callback_data=f"buy:{tariff_key}"
    )
    builder.button(
        text=get_text("btn_back", lang),
        callback_data="tariffs"
    )
    
    builder.adjust(1)
    return builder.as_markup()


def get_back_keyboard(lang: str = "ru", callback_data: str = "back_to_menu") -> InlineKeyboardMarkup:
    """Клавиатура с кнопкой назад"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text=get_text("btn_back", lang),
        callback_data=callback_data
    )
    
    return builder.as_markup()


def get_limit_reached_keyboard(lang: str = "ru") -> InlineKeyboardMarkup:
    """Клавиатура при достижении лимита"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text=get_text("btn_tariffs", lang),
        callback_data="tariffs"
    )
    
    return builder.as_markup()


def get_profile_keyboard(lang: str = "ru") -> InlineKeyboardMarkup:
    """Клавиатура профиля"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text=get_text("btn_tariffs", lang),
        callback_data="tariffs"
    )
    builder.button(
        text=get_text("btn_back", lang),
        callback_data="back_to_menu"
    )
    
    builder.adjust(1)
    return builder.as_markup()
