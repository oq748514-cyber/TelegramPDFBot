import os
import img2pdf
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "8928891655:AAF01-CmMpBxxazrIHLBGvMzfg_PLrnIMYc"


# Welcome message
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to Image to PDF Bot!\n\n"
        "📷 Send me any image, and I'll convert it into a PDF for you.\n\n"
        "Just send a photo to get started!"
    )


# Convert image to PDF
async def image_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]

    file = await context.bot.get_file(photo.file_id)

    image_path = "image.jpg"
    await file.download_to_drive(image_path)

    pdf_path = "output.pdf"

    with open(pdf_path, "wb") as f:
        f.write(img2pdf.convert(image_path))

    with open(pdf_path, "rb") as pdf:
        await update.message.reply_document(pdf)

    os.remove(image_path)
    os.remove(pdf_path)


app = ApplicationBuilder().token(TOKEN).build()

# Register handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.PHOTO, image_handler))

print("🤖 Bot is running...")

app.run_polling()