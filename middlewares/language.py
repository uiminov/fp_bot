from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery

from database import get_async_session
from database.models import get_or_create_user


class LanguageMiddleware(BaseMiddleware):
    """
    Middleware для загрузки языка пользователя из БД
    и добавления информации о пользователе в data
    """
    
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        # Получаем user из события
        user = None
        if isinstance(event, Message):
            user = event.from_user
        elif isinstance(event, CallbackQuery):
            user = event.from_user
        
        if user:
            async_session = get_async_session()
            async with async_session() as session:
                # Получаем или создаем пользователя в БД
                db_user, created = await get_or_create_user(
                    session=session,
                    user_id=user.id,
                    username=user.username,
                    full_name=user.full_name,
                    language="ru"  # Язык по умолчанию для новых пользователей
                )
                
                # Добавляем данные в контекст
                data["db_user"] = db_user
                data["lang"] = db_user.language
                data["session"] = session
                
                return await handler(event, data)
        
        # Если нет user, просто передаем дальше
        data["lang"] = "ru"
        return await handler(event, data)
