import logging
import asyncio  # <-- добавили

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from card_config import BOT_TOKEN, PROFILE


# --- Логирование ---

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


# --- Вспомогательные функции форматирования ---

def format_about() -> str:
    return (
        f"👤 {PROFILE.get('name', 'Без имени')}\n"
        f"{PROFILE.get('title', '')}\n\n"
        f"{PROFILE.get('about', '')}"
    )


def format_skills() -> str:
    skills = PROFILE.get("skills") or []
    if not skills:
        return "Пока нет указанных навыков."
    lines = [f"✅ {s}" for s in skills]
    return "💼 Навыки и компетенции:\n\n" + "\n".join(lines)


def format_contacts() -> str:
    contacts = PROFILE.get("contacts") or {}
    if not contacts:
        return "Контакты пока не указаны."
    lines = [f"{k}: {v}" for k, v in contacts.items()]
    return "📞 Контакты:\n\n" + "\n".join(lines)


def format_socials_text() -> str:
    socials = PROFILE.get("socials") or {}
    if not socials:
        return "Соцсети пока не указаны."
    lines = [f"{name}: {url}" for name, url in socials.items()]
    return "🌐 Соцсети и ссылки:\n\n" + "\n".join(lines)


def build_main_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton("👤 Обо мне", callback_data="about")],
        [InlineKeyboardButton("💼 Навыки", callback_data="skills")],
        [InlineKeyboardButton("📞 Контакты", callback_data="contacts")],
        [InlineKeyboardButton("🌐 Соцсети", callback_data="socials")],
    ]
    return InlineKeyboardMarkup(buttons)


def build_socials_keyboard() -> InlineKeyboardMarkup:
    socials = PROFILE.get("socials") or {}
    buttons = []
    for name, url in socials.items():
        buttons.append([InlineKeyboardButton(name, url=url)])
    # Кнопка «Назад»
    buttons.append([InlineKeyboardButton("⬅ Назад", callback_data="back_to_menu")])
    return InlineKeyboardMarkup(buttons)


# --- Обработчики ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /start — краткое приветствие и меню."""
    if not BOT_TOKEN:
        await update.message.reply_text(
            "❗️ Бот ещё не настроен: создайте файл .env с BOT_TOKEN=ваш_токен или укажите токен в card_config.py."
        )
        return

    text = (
        f"Привет! 👋\n\n"
        f"Это бот-визитка.\n\n"
        f"{PROFILE.get('name', 'Без имени')}\n"
        f"{PROFILE.get('title', '')}\n\n"
        f"Выберите, что хотите посмотреть:"
    )

    await update.message.reply_text(
        text,
        reply_markup=build_main_keyboard(),
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /help."""
    await update.message.reply_text(
        "Это бот-визитка.\n\n"
        "Доступные команды:\n"
        "/start — показать визитку и меню\n"
        "/help — помощь\n\n"
        "Основная информация берётся из файла card_config.py — "
        "меняй его, чтобы обновлять визитку."
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка нажатий на кнопки."""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "about":
        await query.edit_message_text(
            format_about(),
            reply_markup=build_main_keyboard(),
        )

    elif data == "skills":
        await query.edit_message_text(
            format_skills(),
            reply_markup=build_main_keyboard(),
        )

    elif data == "contacts":
        await query.edit_message_text(
            format_contacts(),
            reply_markup=build_main_keyboard(),
        )

    elif data == "socials":
        # Текст + отдельные кнопки-ссылки
        await query.edit_message_text(
            format_socials_text(),
            reply_markup=build_socials_keyboard(),
        )

    elif data == "back_to_menu":
        await query.edit_message_text(
            "Главное меню визитки. Выберите раздел:",
            reply_markup=build_main_keyboard(),
        )


# --- Запуск приложения ---

def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN не задан. Создай файл .env с BOT_TOKEN=твой_токен в папке с ботом или укажи токен в card_config.py."
        )

    # Создаём event loop, чтобы обойти проблему Python 3.14
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_handler))

    application.run_polling()


if __name__ == "__main__":
    main()