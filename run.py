"""
Точка входа. Загружает .env (для локального запуска) и стартует бота.
На Render/Railway переменные окружения задаются в панели хостинга,
.env файл там не нужен — dotenv просто молча ничего не найдёт и не сломается.
"""

from dotenv import load_dotenv

load_dotenv()

from app.bot import main

if __name__ == "__main__":
    main()
