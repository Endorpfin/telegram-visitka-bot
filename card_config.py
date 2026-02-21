# Конфиг бота-визитки.
# Меняй значения в этом файле, чтобы обновлять информацию.

import os

# Загрузка .env (для локального запуска; файл .env не попадает в Git)
_env_path = os.path.join(os.path.dirname(__file__), ".env")
if os.path.isfile(_env_path):
    with open(_env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))

# Токен: переменная BOT_TOKEN (Bothost — в панели; локально — в .env или в окружении)
BOT_TOKEN = os.environ.get("BOT_TOKEN") or ""

PROFILE = {
    "name": "Имя Фамилия",
    "title": "Твоя роль / профессия (например: Python-разработчик, маркетолог, психолог)",
    "about": (
        "Кратко о себе: чем занимаешься, какой опыт, чем можешь быть полезен.\n"
        "Например: Занимаюсь разработкой Telegram-ботов и веб-сервисов, "
        "помогаю бизнесу автоматизировать процессы."
    ),
    "skills": [
        "Навык 1 (например: Python, Telegram Bot API)",
        "Навык 2 (например: Работа с базами данных)",
        "Навык 3 (например: Наставничество / обучение)",
    ],
    # Текстовые контакты
    "contacts": {
        "Email": "you@example.com",
        "Телефон": "+7 999 123-45-67",
        "Город": "Москва",
    },
    # Кликабельные кнопки-ссылки
    "socials": {
        "Telegram": "https://t.me/твой_ник",
        "GitHub": "https://github.com/твой_логин",
        "LinkedIn": "https://www.linkedin.com/in/твой_профиль",
        # Можно добавить/убрать:
        # "Instagram": "https://instagram.com/...",
    },
}