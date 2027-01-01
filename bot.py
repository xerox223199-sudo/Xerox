import os
from dotenv import load_dotenv
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton(
                "🎮 OPEN XERION APP",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "⚡ WELCOME TO XERION GAME STORE\n\n"
        "Your Gaming Top-up Center.\n"
        "Press the button below to open our Mini App.",
        reply_markup=reply_markup
    )

def main():

    if not TOKEN or not WEBAPP_URL:
        raise ValueError("BOT_TOKEN or WEBAPP_URL missing in .env")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("XERION BOT STARTED...")

    app.run_polling()

if __name__ == "__main__":
    main()
