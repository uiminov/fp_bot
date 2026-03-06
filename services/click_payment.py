from datetime import datetime, timedelta
from typing import Optional
import logging

from aiogram import Bot
from aiogram.types import LabeledPrice

from config import Config, TARIFFS, SUBSCRIPTION_DURATION_DAYS
from locales import get_text

logger = logging.getLogger(__name__)


class ClickPaymentService:
    """Сервис для работы с платежами через Click.uz (Telegram Payments API)"""
    
    def __init__(self, bot: Bot):
        self.bot = bot
        self.provider_token = Config.CLICK_PROVIDER_TOKEN
    
    async def create_invoice(
        self,
        chat_id: int,
        tariff_key: str,
        lang: str = "ru"
    ) -> bool:
        """
        Создание и отправка инвойса для оплаты
        
        Args:
            chat_id: ID чата для отправки инвойса
            tariff_key: Ключ тарифа (basic, standard, premium, vip)
            lang: Язык пользователя
            
        Returns:
            True если инвойс успешно отправлен
        """
        if tariff_key not in TARIFFS:
            logger.error(f"Unknown tariff: {tariff_key}")
            return False
        
        tariff = TARIFFS[tariff_key]
        
        # Формируем название и описание
        tariff_name = tariff["name"][lang]
        
        # Лимит для описания
        if tariff["daily_limit"] == -1:
            limit_text = get_text("unlimited", lang)
        else:
            limit_text = get_text("downloads_per_day", lang, count=tariff["daily_limit"])
        
        title = get_text("payment_title", lang, tariff=tariff_name)
        description = get_text(
            "payment_description",
            lang,
            days=SUBSCRIPTION_DURATION_DAYS,
            limit=limit_text
        )
        
        # Цена в тийинах (1 сум = 100 тийин)
        # Telegram Payments требует цену в минимальных единицах валюты
        price_amount = tariff["price_uzs"] * 100
        
        prices = [
            LabeledPrice(
                label=tariff_name,
                amount=price_amount
            )
        ]
        
        try:
            await self.bot.send_invoice(
                chat_id=chat_id,
                title=title,
                description=description,
                payload=f"subscription:{tariff_key}",
                provider_token=self.provider_token,
                currency="UZS",
                prices=prices,
                start_parameter=f"buy_{tariff_key}",
                need_name=False,
                need_phone_number=False,
                need_email=False,
                need_shipping_address=False,
                is_flexible=False
            )
            logger.info(f"Invoice sent to {chat_id} for tariff {tariff_key}")
            return True
            
        except Exception as e:
            logger.error(f"Error sending invoice: {e}")
            return False
    
    @staticmethod
    def parse_payload(payload: str) -> Optional[tuple[str, str]]:
        """
        Парсинг payload из инвойса
        
        Args:
            payload: Строка payload (например, "subscription:premium")
            
        Returns:
            Кортеж (тип, значение) или None
        """
        try:
            parts = payload.split(":")
            if len(parts) == 2:
                return parts[0], parts[1]
        except:
            pass
        return None
    
    @staticmethod
    def calculate_expiry_date() -> datetime:
        """Расчет даты окончания подписки"""
        return datetime.utcnow() + timedelta(days=SUBSCRIPTION_DURATION_DAYS)


# Функция для создания сервиса
def create_payment_service(bot: Bot) -> ClickPaymentService:
    """Создание экземпляра платежного сервиса"""
    return ClickPaymentService(bot)
