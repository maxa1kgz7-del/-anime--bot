import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    ContextTypes, filters
)

TOKEN = os.getenv("8824111780:AAHRZErBJhNvKhmf_b7zXSloOyIl6W69OKE")

buttons = [
    ["🔎 Anime qidirish", "🍥 Anime ro‘yxati"],
    ["🎬 Qismlarni tomosha qilish"],
    ["⭐ Mashhur animelar", "🆕 Yangi anime"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = ReplyKeyboardMarkup(buttons, resize_keyboard=True)
    await update.message.reply_text(
        "🍥 Anime botga xush kelibsiz!",
        reply_markup=keyboard
    )

async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🍥 Anime ro‘yxati":
        await update.message.reply_text("Hozircha anime ro‘yxati bo‘sh.")
    elif text == "🔎 Anime qidirish":
        await update.message.reply_text("Anime nomini yozing.")
    elif text == "🎬 Qismlarni tomosha qilish":
        await update.message.reply_text("Anime va qismni tanlang.")
    elif text == "⭐ Mashhur animelar":
        await update.message.reply_text("Mashhur animelar tez orada!")
    elif text == "🆕 Yangi anime":
        await update.message.reply_text("Yangi animelar tez orada!")
    else:
        await update.message.reply_text("Menyu tugmalaridan foydalaning.")

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN sozlanmagan!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))
    app.run_polling()

if __name__ == "__main__":
    main()
