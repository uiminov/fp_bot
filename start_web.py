#!/usr/bin/env python3
"""
Запуск FastAPI сервера для Telegram Web App
"""
import uvicorn
import sys
from pathlib import Path

# Добавляем корень проекта в path
sys.path.insert(0, str(Path(__file__).parent))

if __name__ == "__main__":
    # Запуск сервера на порту 8000
    uvicorn.run(
        "web_app.app:app",
        host="0.0.0.0",
        port=8000,
        reload=False
    )
