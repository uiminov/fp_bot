from datetime import datetime
from typing import Any, Awaitable, Callable, Dict, Optional

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message

from database.models import User
from config import TARIFFS
from locales import get_text
from keyboards import get_limit_reached_keyboard


class LimitsMiddleware(BaseMiddleware):
    """
    Middleware для проверки лимитов скачивания.
    Применяется только к обработчикам скачивания.
    """
    
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        db_user: Optional[User] = data.get("db_user")
        lang: str = data.get("lang", "ru")
        
        if not db_user:
            return await handler(event, data)
        
        # Проверяем лимиты
        can_download, error_message = self._check_limits(db_user, lang)
        
        if not can_download:
            if isinstance(event, Message):
                await event.answer(
                    error_message,
                    reply_markup=get_limit_reached_keyboard(lang),
                    parse_mode="HTML"
                )
            return None
        
        # Добавляем информацию о доступных скачиваниях
        data["can_download"] = True
        data["downloads_info"] = self._get_downloads_info(db_user)
        
        return await handler(event, data)
    
    def _check_limits(self, user: User, lang: str) -> tuple[bool, str]:
        """
        Проверка лимитов пользователя.
        Возвращает (can_download, error_message)
        """
        # Проверяем активную подписку
        if user.has_active_subscription():
            # Сбрасываем дневной счетчик если нужно
            user.reset_daily_downloads_if_needed()
            
            # Получаем лимит тарифа
            tariff = TARIFFS.get(user.subscription_type, {})
            daily_limit = tariff.get("daily_limit", 0)
            
            # VIP - безлимит
            if daily_limit == -1:
                return True, ""
            
            # Проверяем дневной лимит
            if user.daily_downloads >= daily_limit:
                return False, get_text(
                    "daily_limit_reached",
                    lang,
                    limit=daily_limit
                )
            
            return True, ""
        
        # Нет активной подписки - проверяем бесплатные скачивания
        if user.free_downloads_left > 0:
            return True, ""
        
        # Если была подписка, но истекла
        if user.subscription_type != "free" and user.subscription_expiry:
            if datetime.utcnow() > user.subscription_expiry:
                return False, get_text("subscription_expired", lang)
        
        # Бесплатные скачивания закончились
        return False, get_text("limit_reached", lang)
    
    def _get_downloads_info(self, user: User) -> dict:
        """Получение информации о доступных скачиваниях"""
        if user.has_active_subscription():
            tariff = TARIFFS.get(user.subscription_type, {})
            daily_limit = tariff.get("daily_limit", 0)
            
            if daily_limit == -1:
                remaining = "∞"
            else:
                remaining = daily_limit - user.daily_downloads
            
            return {
                "type": "subscription",
                "remaining": remaining,
                "daily_limit": daily_limit
            }
        
        return {
            "type": "free",
            "remaining": user.free_downloads_left,
            "daily_limit": None
        }
