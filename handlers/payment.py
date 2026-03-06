import logging

from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, PreCheckoutQuery

from database import get_async_session
from database.models import User, update_user_subscription
from locales import get_text, get_subscription_name
from keyboards import get_main_menu_keyboard
from services import ClickPaymentService
from config import TARIFFS

logger = logging.getLogger(__name__)

router = Router(name="payment")


@router.callback_query(F.data.startswith("buy:"))
async def callback_buy_tariff(callback: CallbackQuery, db_user: User, lang: str, bot: Bot):
    """Обработка нажатия кнопки покупки тарифа"""
    tariff_key = callback.data.split(":")[1]
    
    if tariff_key not in TARIFFS:
        await callback.answer("Tariff not found", show_alert=True)
        return
    
    # Проверяем, есть ли уже активная подписка
    if db_user.has_active_subscription():
        await callback.answer(
            get_text("subscription_already_active", lang),
            show_alert=True
        )
        return
    
    await callback.answer()
    
    # Создаем платежный сервис и отправляем инвойс
    payment_service = ClickPaymentService(bot)
    success = await payment_service.create_invoice(
        chat_id=callback.from_user.id,
        tariff_key=tariff_key,
        lang=lang
    )
    
    if not success:
        await callback.message.answer(
            get_text("error_general", lang),
            parse_mode="HTML"
        )


@router.pre_checkout_query()
async def process_pre_checkout(pre_checkout: PreCheckoutQuery, bot: Bot):
    """
    Обработка pre_checkout_query от Telegram
    Здесь можно проверить доступность товара перед оплатой
    """
    from database import get_async_session
    from database.models import get_user
    
    payload = pre_checkout.invoice_payload
    parsed = ClickPaymentService.parse_payload(payload)
    
    if not parsed:
        await bot.answer_pre_checkout_query(
            pre_checkout.id,
            ok=False,
            error_message="Invalid payment payload"
        )
        return
    
    payment_type, tariff_key = parsed
    
    if payment_type != "subscription" or tariff_key not in TARIFFS:
        await bot.answer_pre_checkout_query(
            pre_checkout.id,
            ok=False,
            error_message="Invalid tariff"
        )
        return
    
    # Проверяем, есть ли у пользователя уже активная подписка
    async_session = get_async_session()
    async with async_session() as session:
        user = await get_user(session, pre_checkout.from_user.id)
        if user and user.has_active_subscription():
            # Получаем язык пользователя для сообщения об ошибке
            lang = user.language if user.language in ["ru", "uz", "en"] else "ru"
            await bot.answer_pre_checkout_query(
                pre_checkout.id,
                ok=False,
                error_message=get_text("subscription_already_active", lang)
            )
            return
    
    # Всё ок, подтверждаем оплату
    await bot.answer_pre_checkout_query(pre_checkout.id, ok=True)
    logger.info(f"Pre-checkout approved for user {pre_checkout.from_user.id}, tariff: {tariff_key}")


@router.message(F.successful_payment)
async def process_successful_payment(message: Message, db_user: User, lang: str):
    """Обработка успешной оплаты"""
    payment = message.successful_payment
    payload = payment.invoice_payload
    
    parsed = ClickPaymentService.parse_payload(payload)
    
    if not parsed:
        logger.error(f"Invalid payload in successful payment: {payload}")
        await message.answer(
            get_text("error_general", lang),
            parse_mode="HTML"
        )
        return
    
    payment_type, tariff_key = parsed
    
    if payment_type == "subscription" and tariff_key in TARIFFS:
        # Активируем подписку
        expiry = ClickPaymentService.calculate_expiry_date()
        
        async_session = get_async_session()
        async with async_session() as session:
            await update_user_subscription(
                session=session,
                user_id=db_user.user_id,
                subscription_type=tariff_key,
                expiry=expiry
            )
        
        tariff_name = get_subscription_name(tariff_key, lang)
        expiry_str = expiry.strftime("%d.%m.%Y")
        
        await message.answer(
            get_text(
                "payment_success",
                lang,
                tariff=tariff_name,
                expiry=expiry_str
            ),
            reply_markup=get_main_menu_keyboard(lang),
            parse_mode="HTML"
        )
        
        logger.info(
            f"Subscription activated for user {db_user.user_id}: "
            f"{tariff_key} until {expiry_str}"
        )
    else:
        logger.error(f"Unknown payment type: {payment_type}")
        await message.answer(
            get_text("error_general", lang),
            parse_mode="HTML"
        )
