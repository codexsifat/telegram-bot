import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from deep_translator import GoogleTranslator

TOKEN = os.environ.get("8612171957:AAF5eVgJ0QZPj0xZ_Ll232ApmvJye0e4QJM")

# Start message
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send any text, I will translate to Bangla 🇧🇩")

# Translate
async def translate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    try:
        result = GoogleTranslator(source='auto', target='bn').translate(text)
        await update.message.reply_text(result)
    except:
        await update.message.reply_text("Error! Try again.")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.COMMAND, start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate))

print("Bot is running...")
app.run_polling()
