from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8294519894:AAHbEu--9yj8yUG8y2JU4dL5nfvz_EKCacc"

async def photo_receiver(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        file_id = update.message.photo[-1].file_id  # беремо найвищу якість
        context.bot_data['photo_id'] = file_id
        await update.message.reply_text("Фото отримано! Тепер бот може його надсилати.")

async def send_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if 'photo_id' in context.bot_data:
        await update.message.reply_photo(context.bot_data['photo_id'])
    else:
        await update.message.reply_text("Фото ще не отримано.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.PHOTO, photo_receiver))
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), send_photo))

app.run_polling()
