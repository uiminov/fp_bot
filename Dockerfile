FROM python:3.11-slim

# Устанавливаем переменные окружения
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

# Устанавливаем системные зависимости для Playwright/Chromium
RUN apt-get update && apt-get install -y --no-install-recommends \
    # Зависимости для Playwright
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libcairo2 \
    libatspi2.0-0 \
    libgtk-3-0 \
    # Дополнительные зависимости
    wget \
    ca-certificates \
    fonts-liberation \
    libappindicator3-1 \
    libnss3-tools \
    libxss1 \
    xdg-utils \
    # Очистка кэша apt
    && rm -rf /var/lib/apt/lists/*

# Создаем рабочую директорию
WORKDIR /app

# Копируем файл зависимостей
COPY requirements.txt .

# Устанавливаем Python зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Устанавливаем Playwright и браузер Chromium
RUN playwright install chromium
RUN playwright install-deps chromium

# Копируем код приложения
COPY . .

# Создаем директорию для загрузок
RUN mkdir -p downloads

# Запускаем бота
CMD ["python", "bot.py"]
