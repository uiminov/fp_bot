from datetime import datetime, date
from typing import Optional

from sqlalchemy import BigInteger, String, Integer, DateTime, Date, select
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncSession

from database.db import Base
from config import FREE_DOWNLOADS_COUNT


class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False, index=True)
    username: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    full_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    language: Mapped[str] = mapped_column(String(5), default="ru")
    
    # Бесплатные скачивания (единоразово для новых пользователей)
    free_downloads_left: Mapped[int] = mapped_column(Integer, default=FREE_DOWNLOADS_COUNT)
    
    # Подписка
    subscription_type: Mapped[str] = mapped_column(String(20), default="free")  # free/basic/standard/premium/vip
    subscription_expiry: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Ежедневные скачивания (сбрасываются каждый день)
    daily_downloads: Mapped[int] = mapped_column(Integer, default=0)
    last_download_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Метаданные
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<User(id={self.id}, user_id={self.user_id}, subscription={self.subscription_type})>"
    
    def has_active_subscription(self) -> bool:
        """Проверка активной подписки"""
        if self.subscription_type == "free":
            return False
        if self.subscription_expiry is None:
            return False
        return datetime.utcnow() < self.subscription_expiry
    
    def reset_daily_downloads_if_needed(self) -> bool:
        """Сброс ежедневных скачиваний, если наступил новый день"""
        today = date.today()
        if self.last_download_date != today:
            self.daily_downloads = 0
            self.last_download_date = today
            return True
        return False


# CRUD операции
async def get_user(session: AsyncSession, user_id: int) -> Optional[User]:
    """Получение пользователя по user_id"""
    result = await session.execute(
        select(User).where(User.user_id == user_id)
    )
    return result.scalar_one_or_none()


async def create_user(
    session: AsyncSession,
    user_id: int,
    username: Optional[str] = None,
    full_name: Optional[str] = None,
    language: str = "ru"
) -> User:
    """Создание нового пользователя"""
    user = User(
        user_id=user_id,
        username=username,
        full_name=full_name,
        language=language
    )
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user


async def get_or_create_user(
    session: AsyncSession,
    user_id: int,
    username: Optional[str] = None,
    full_name: Optional[str] = None,
    language: str = "ru"
) -> tuple[User, bool]:
    """Получение или создание пользователя. Возвращает (user, created)"""
    user = await get_user(session, user_id)
    if user:
        # Обновляем информацию о пользователе
        if username and user.username != username:
            user.username = username
        if full_name and user.full_name != full_name:
            user.full_name = full_name
        await session.commit()
        return user, False
    
    user = await create_user(session, user_id, username, full_name, language)
    return user, True


async def update_user_language(session: AsyncSession, user_id: int, language: str) -> Optional[User]:
    """Обновление языка пользователя"""
    user = await get_user(session, user_id)
    if user:
        user.language = language
        await session.commit()
        await session.refresh(user)
    return user


async def update_user_subscription(
    session: AsyncSession,
    user_id: int,
    subscription_type: str,
    expiry: datetime
) -> Optional[User]:
    """Обновление подписки пользователя"""
    user = await get_user(session, user_id)
    if user:
        user.subscription_type = subscription_type
        user.subscription_expiry = expiry
        user.daily_downloads = 0  # Сброс счетчика при новой подписке
        await session.commit()
        await session.refresh(user)
    return user


async def decrement_free_downloads(session: AsyncSession, user_id: int) -> Optional[User]:
    """Уменьшение количества бесплатных скачиваний"""
    user = await get_user(session, user_id)
    if user and user.free_downloads_left > 0:
        user.free_downloads_left -= 1
        await session.commit()
        await session.refresh(user)
    return user


async def increment_daily_downloads(session: AsyncSession, user_id: int) -> Optional[User]:
    """Увеличение счетчика ежедневных скачиваний"""
    user = await get_user(session, user_id)
    if user:
        user.reset_daily_downloads_if_needed()
        user.daily_downloads += 1
        await session.commit()
        await session.refresh(user)
    return user
