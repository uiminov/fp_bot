from database.db import init_db, get_session, Base, _init_engine
from database.models import User


def get_async_session():
    """Получение async_session (ленивая инициализация)"""
    from database.db import async_session
    _init_engine()
    return async_session


__all__ = ["init_db", "get_session", "get_async_session", "Base", "User"]
