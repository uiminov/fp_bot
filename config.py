import os
import json
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Telegram Bot
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    
    # Click.uz Payment Provider Token
    CLICK_PROVIDER_TOKEN: str = os.getenv("CLICK_PROVIDER_TOKEN", "")
    
    # Freepik Cookies (JSON string)
    @staticmethod
    def get_freepik_cookies() -> list:
        cookies_str = os.getenv("FREEPIK_COOKIES", "[]")
        try:
            return json.loads(cookies_str)
        except json.JSONDecodeError:
            return []
    
    # Admin IDs
    @staticmethod
    def get_admin_ids() -> list[int]:
        admin_str = os.getenv("ADMIN_IDS", "")
        if not admin_str:
            return []
        return [int(x.strip()) for x in admin_str.split(",") if x.strip()]


# Тарифные планы
TARIFFS = {
    "basic": {
        "name": {
            "ru": "Базовый",
            "uz": "Asosiy",
            "en": "Basic"
        },
        "price_uzs": 19000,
        "daily_limit": 5
    },
    "standard": {
        "name": {
            "ru": "Стандарт",
            "uz": "Standart",
            "en": "Standard"
        },
        "price_uzs": 29000,
        "daily_limit": 10
    },
    "premium": {
        "name": {
            "ru": "Премиум",
            "uz": "Premium",
            "en": "Premium"
        },
        "price_uzs": 39000,
        "daily_limit": 20
    },
    "vip": {
        "name": {
            "ru": "VIP",
            "uz": "VIP",
            "en": "VIP"
        },
        "price_uzs": 99000,
        "daily_limit": -1  # -1 = unlimited
    }
}

# Количество бесплатных скачиваний для новых пользователей
FREE_DOWNLOADS_COUNT = 3

# Срок действия подписки в днях
SUBSCRIPTION_DURATION_DAYS = 30
