
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 Добро пожаловать в GIFТ!\n\n"
        "Я помогу искать Telegram NFT-подарки.\n\n"
        "Доступные команды:\n"
        "/search — поиск подарков\n"
        "/floor — минимальные цены\n"
        "/rare — редкие подарки\n"
        "/price — цена подарка\n"
        "/top — топ подарков\n"
        "/model — поиск по модели\n"
        "/background — поиск по фону\n"
        "/symbol — поиск по символу\n"
        "/number — поиск по номеру\n"
        "/alerts — уведомления\n"
        "/help — помощь"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔎 Поиск подарков будет подключён на следующем этапе."
    )

async def floor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 Раздел минимальных цен будет подключён на следующем этапе."
    )

async def rare(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✨ Поиск редких подарков будет подключён на следующем этапе."
    )

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💰 Укажи подарок: /price название"
    )

async def top(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🏆 Рейтинг подарков будет подключён на следующем этапе."
    )

async def model(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🎨 Поиск по модели будет подключён.")

async def background(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🖼 Поиск по фону будет подключён.")

async def symbol(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔣 Поиск по символу будет подключён.")

async def number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔢 Поиск по номеру будет подключён.")

async def alerts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔔 Уведомления будут подключены на следующем этапе."
    )

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not token:
        raise RuntimeError("Не задан TELEGRAM_BOT_TOKEN")

    app = Application.builder().token(token).build()

    commands = {
        "start": start,
        "help": help_command,
        "search": search,
        "floor": floor,
        "rare": rare,
        "price": price,
        "top": top,
        "model": model,
        "background": background,
        "symbol": symbol,
        "number": number,
        "alerts": alerts,
    }

    for name, handler in commands.items():
        app.add_handler(CommandHandler(name, handler))

    print("GIFТ запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
