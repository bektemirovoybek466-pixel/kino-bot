from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8751278046:AAG-rBSxWVomdf5W7ssB6DQuJenmL7wwW2w"

movies = {
    "jazolovchi": "🎬 JAZOLOVCHI BARCHA QISMLAR\n\n1-qism: https://example.com/1\n2-qism: https://example.com/2\n3-qism: https://example.com/3"
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["🎬 Kino qidirish"]]
    await update.message.reply_text(
        "🎬 JAZOLOVCHI KINO BOTGA XUSH KELIBSIZ!\n\nKino nomini yozing 👇",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

async def search_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "🎬 kino qidirish":
        await update.message.reply_text("Kino nomini yozing:")
        return

    if text in movies:
        await update.message.reply_text(movies[text])
    else:
        await update.message.reply_text("❌ Kino topilmadi!")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_movie))

print("Bot ishga tushdi...")
app.run_polling()