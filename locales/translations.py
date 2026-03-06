# Переводы для бота на трех языках: русский, узбекский, английский

TRANSLATIONS = {
    # Приветствие и старт
    "welcome": {
        "ru": "👋 Добро пожаловать в Freepik Downloader!\n\nЯ помогу вам скачивать премиум-файлы с Freepik.\n\n🎁 У вас есть {free_downloads} бесплатных скачиваний!",
        "uz": "👋 Freepik Downloader-ga xush kelibsiz!\n\nMen sizga Freepik-dan premium fayllarni yuklab olishda yordam beraman.\n\n🎁 Sizda {free_downloads} ta bepul yuklab olish mavjud!",
        "en": "👋 Welcome to Freepik Downloader!\n\nI'll help you download premium files from Freepik.\n\n🎁 You have {free_downloads} free downloads!"
    },
    
    "choose_language": {
        "ru": "🌐 Выберите язык / Tilni tanlang / Choose language:",
        "uz": "🌐 Выберите язык / Tilni tanlang / Choose language:",
        "en": "🌐 Выберите язык / Tilni tanlang / Choose language:"
    },
    
    "language_changed": {
        "ru": "✅ Язык изменен на Русский",
        "uz": "✅ Til O'zbek tiliga o'zgartirildi",
        "en": "✅ Language changed to English"
    },
    
    # Главное меню
    "main_menu": {
        "ru": "📋 <b>Главное меню</b>\n\nОтправьте мне ссылку на файл с Freepik для скачивания.\n\n📊 Ваш статус:\n• Тариф: {subscription}\n• Осталось сегодня: {downloads_left}",
        "uz": "📋 <b>Asosiy menyu</b>\n\nYuklab olish uchun menga Freepik-dan fayl havolasini yuboring.\n\n📊 Sizning holatiz:\n• Tarif: {subscription}\n• Bugun qoldi: {downloads_left}",
        "en": "📋 <b>Main Menu</b>\n\nSend me a Freepik file link to download.\n\n📊 Your status:\n• Plan: {subscription}\n• Remaining today: {downloads_left}"
    },
    
    # Кнопки
    "btn_tariffs": {
        "ru": "💎 Тарифы",
        "uz": "💎 Tariflar",
        "en": "💎 Pricing"
    },
    
    "btn_profile": {
        "ru": "👤 Профиль",
        "uz": "👤 Profil",
        "en": "👤 Profile"
    },
    
    "btn_help": {
        "ru": "❓ Помощь",
        "uz": "❓ Yordam",
        "en": "❓ Help"
    },
    
    "btn_language": {
        "ru": "🌐 Язык",
        "uz": "🌐 Til",
        "en": "🌐 Language"
    },
    
    "btn_back": {
        "ru": "◀️ Назад",
        "uz": "◀️ Orqaga",
        "en": "◀️ Back"
    },
    
    "btn_buy": {
        "ru": "Купить",
        "uz": "Sotib olish",
        "en": "Buy"
    },
    
    # Тарифы
    "tariffs_title": {
        "ru": "💎 <b>Тарифные планы</b>\n\nВыберите подходящий тариф:",
        "uz": "💎 <b>Tarif rejalari</b>\n\nO'zingizga mos tarifni tanlang:",
        "en": "💎 <b>Pricing Plans</b>\n\nChoose a suitable plan:"
    },
    
    "tariff_info": {
        "ru": "📦 <b>{name}</b>\n\n💰 Цена: {price_uzs:,} сум\n📅 Срок: 30 дней\n📥 Лимит: {limit}",
        "uz": "📦 <b>{name}</b>\n\n💰 Narx: {price_uzs:,} so'm\n📅 Muddat: 30 kun\n📥 Limit: {limit}",
        "en": "📦 <b>{name}</b>\n\n💰 Price: {price_uzs:,} UZS\n📅 Duration: 30 days\n📥 Limit: {limit}"
    },
    
    "downloads_per_day": {
        "ru": "{count} в день",
        "uz": "kuniga {count} ta",
        "en": "{count}/day"
    },
    
    "unlimited": {
        "ru": "Безлимит",
        "uz": "Cheksiz",
        "en": "Unlimited"
    },
    
    # Профиль
    "profile": {
        "ru": "👤 <b>Ваш профиль</b>\n\n🆔 ID: <code>{user_id}</code>\n📦 Тариф: {subscription}\n📅 Действует до: {expiry}\n\n📊 <b>Статистика:</b>\n• Бесплатных осталось: {free_left}\n• Скачано сегодня: {daily_downloads}\n• Лимит в день: {daily_limit}",
        "uz": "👤 <b>Sizning profilingiz</b>\n\n🆔 ID: <code>{user_id}</code>\n📦 Tarif: {subscription}\n📅 Amal qiladi: {expiry}\n\n📊 <b>Statistika:</b>\n• Bepul qoldi: {free_left}\n• Bugun yuklandi: {daily_downloads}\n• Kunlik limit: {daily_limit}",
        "en": "👤 <b>Your Profile</b>\n\n🆔 ID: <code>{user_id}</code>\n📦 Plan: {subscription}\n📅 Valid until: {expiry}\n\n📊 <b>Statistics:</b>\n• Free remaining: {free_left}\n• Downloaded today: {daily_downloads}\n• Daily limit: {daily_limit}"
    },
    
    "no_subscription": {
        "ru": "Нет подписки",
        "uz": "Obuna yo'q",
        "en": "No subscription"
    },
    
    "free_plan": {
        "ru": "Бесплатный",
        "uz": "Bepul",
        "en": "Free"
    },
    
    # Скачивание
    "send_link": {
        "ru": "🔗 Отправьте ссылку на файл с Freepik:",
        "uz": "🔗 Freepik-dan fayl havolasini yuboring:",
        "en": "🔗 Send a Freepik file link:"
    },
    
    "invalid_link": {
        "ru": "❌ Неверная ссылка. Пожалуйста, отправьте корректную ссылку на Freepik.\n\nПример: https://www.freepik.com/...",
        "uz": "❌ Noto'g'ri havola. Iltimos, to'g'ri Freepik havolasini yuboring.\n\nMisol: https://www.freepik.com/...",
        "en": "❌ Invalid link. Please send a correct Freepik link.\n\nExample: https://www.freepik.com/..."
    },
    
    "downloading": {
        "ru": "⏳ Скачиваю файл, подождите...",
        "uz": "⏳ Fayl yuklanmoqda, kuting...",
        "en": "⏳ Downloading file, please wait..."
    },
    
    "download_success": {
        "ru": "✅ Файл успешно скачан!\n\n📥 Осталось скачиваний сегодня: {remaining}",
        "uz": "✅ Fayl muvaffaqiyatli yuklandi!\n\n📥 Bugun qolgan yuklab olishlar: {remaining}",
        "en": "✅ File downloaded successfully!\n\n📥 Remaining downloads today: {remaining}"
    },
    
    "download_error": {
        "ru": "❌ Ошибка при скачивании файла. Попробуйте позже или обратитесь в поддержку.",
        "uz": "❌ Faylni yuklashda xatolik. Keyinroq urinib ko'ring yoki qo'llab-quvvatlash xizmatiga murojaat qiling.",
        "en": "❌ Error downloading file. Please try again later or contact support."
    },
    
    # Лимиты
    "limit_reached": {
        "ru": "⚠️ <b>Лимит исчерпан!</b>\n\nВы использовали все бесплатные скачивания.\n\nДля продолжения работы выберите один из тарифов:",
        "uz": "⚠️ <b>Limit tugadi!</b>\n\nSiz barcha bepul yuklab olishlarni ishlatdingiz.\n\nDavom etish uchun tariflardan birini tanlang:",
        "en": "⚠️ <b>Limit reached!</b>\n\nYou've used all free downloads.\n\nTo continue, choose one of the plans:"
    },
    
    "daily_limit_reached": {
        "ru": "⚠️ <b>Дневной лимит исчерпан!</b>\n\nВы достигли лимита скачиваний на сегодня ({limit}).\n\nПриходите завтра или обновите тариф для увеличения лимита.",
        "uz": "⚠️ <b>Kunlik limit tugadi!</b>\n\nSiz bugungi yuklab olish limitiga yetdingiz ({limit}).\n\nErtaga keling yoki limitni oshirish uchun tarifni yangilang.",
        "en": "⚠️ <b>Daily limit reached!</b>\n\nYou've reached your download limit for today ({limit}).\n\nCome back tomorrow or upgrade your plan for more downloads."
    },
    
    "subscription_expired": {
        "ru": "⚠️ <b>Подписка истекла!</b>\n\nВаша подписка закончилась. Продлите её для продолжения работы.",
        "uz": "⚠️ <b>Obuna tugadi!</b>\n\nObunangiz muddati tugadi. Davom etish uchun uni uzaytiring.",
        "en": "⚠️ <b>Subscription expired!</b>\n\nYour subscription has ended. Renew it to continue."
    },
    
    # Оплата
    "payment_title": {
        "ru": "Подписка {tariff}",
        "uz": "{tariff} obunasi",
        "en": "{tariff} Subscription"
    },
    
    "payment_description": {
        "ru": "Подписка на {days} дней. Лимит: {limit}",
        "uz": "{days} kunlik obuna. Limit: {limit}",
        "en": "Subscription for {days} days. Limit: {limit}"
    },
    
    "payment_success": {
        "ru": "🎉 <b>Оплата успешна!</b>\n\nВаша подписка <b>{tariff}</b> активирована.\n📅 Действует до: {expiry}\n\nСпасибо за покупку!",
        "uz": "🎉 <b>To'lov muvaffaqiyatli!</b>\n\n<b>{tariff}</b> obunangiz faollashtirildi.\n📅 Amal qiladi: {expiry}\n\nXarid uchun rahmat!",
        "en": "🎉 <b>Payment successful!</b>\n\nYour <b>{tariff}</b> subscription is activated.\n📅 Valid until: {expiry}\n\nThank you for your purchase!"
    },
    
    "payment_cancelled": {
        "ru": "❌ Оплата отменена.",
        "uz": "❌ To'lov bekor qilindi.",
        "en": "❌ Payment cancelled."
    },
    
    # Помощь
    "help": {
        "ru": "❓ <b>Помощь</b>\n\n<b>Как пользоваться ботом:</b>\n1. Отправьте ссылку на файл с Freepik\n2. Дождитесь скачивания\n3. Получите файл в чате\n\n<b>Команды:</b>\n/start - Запустить бота\n/tariffs - Тарифы\n/profile - Ваш профиль\n/language - Сменить язык\n/help - Помощь\n\n<b>Поддержка:</b> @uiminov",
        "uz": "❓ <b>Yordam</b>\n\n<b>Botdan qanday foydalanish:</b>\n1. Freepik-dan fayl havolasini yuboring\n2. Yuklab olishni kuting\n3. Faylni chatda oling\n\n<b>Buyruqlar:</b>\n/start - Botni ishga tushirish\n/tariffs - Tariflar\n/profile - Profilingiz\n/language - Tilni o'zgartirish\n/help - Yordam\n\n<b>Qo'llab-quvvatlash:</b> @uiminov",
        "en": "❓ <b>Help</b>\n\n<b>How to use the bot:</b>\n1. Send a Freepik file link\n2. Wait for download\n3. Receive file in chat\n\n<b>Commands:</b>\n/start - Start bot\n/tariffs - Pricing\n/profile - Your profile\n/language - Change language\n/help - Help\n\n<b>Support:</b> @uiminov"
    },
    
    # Ошибки
    "error_general": {
        "ru": "❌ Произошла ошибка. Попробуйте позже.",
        "uz": "❌ Xatolik yuz berdi. Keyinroq urinib ko'ring.",
        "en": "❌ An error occurred. Please try again later."
    },
    
    "error_not_registered": {
        "ru": "❌ Вы не зарегистрированы. Нажмите /start",
        "uz": "❌ Siz ro'yxatdan o'tmagansiz. /start bosing",
        "en": "❌ You are not registered. Press /start"
    },
    
    "subscription_already_active": {
        "ru": "⚠️ У вас уже есть активная подписка!",
        "uz": "⚠️ Sizda allaqachon faol obuna mavjud!",
        "en": "⚠️ You already have an active subscription!"
    }
}


def get_text(key: str, lang: str = "ru", **kwargs) -> str:
    """
    Получение текста на нужном языке
    
    Args:
        key: Ключ перевода
        lang: Код языка (ru, uz, en)
        **kwargs: Параметры для форматирования
    
    Returns:
        Отформатированный текст на нужном языке
    """
    if key not in TRANSLATIONS:
        return f"[Missing translation: {key}]"
    
    text = TRANSLATIONS[key].get(lang, TRANSLATIONS[key].get("ru", ""))
    
    if kwargs:
        try:
            return text.format(**kwargs)
        except KeyError:
            return text
    
    return text


# Названия языков для кнопок
LANGUAGE_NAMES = {
    "ru": "🇷🇺 Русский",
    "uz": "🇺🇿 O'zbek",
    "en": "🇬🇧 English"
}

# Названия подписок
SUBSCRIPTION_NAMES = {
    "free": {
        "ru": "Бесплатный",
        "uz": "Bepul",
        "en": "Free"
    },
    "basic": {
        "ru": "Базовый",
        "uz": "Asosiy",
        "en": "Basic"
    },
    "standard": {
        "ru": "Стандарт",
        "uz": "Standart",
        "en": "Standard"
    },
    "premium": {
        "ru": "Премиум",
        "uz": "Premium",
        "en": "Premium"
    },
    "vip": {
        "ru": "VIP",
        "uz": "VIP",
        "en": "VIP"
    }
}


def get_subscription_name(subscription_type: str, lang: str = "ru") -> str:
    """Получение названия подписки на нужном языке"""
    if subscription_type not in SUBSCRIPTION_NAMES:
        return subscription_type
    return SUBSCRIPTION_NAMES[subscription_type].get(lang, subscription_type)

