import os
import img2pdf

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Read the bot token from an environment variable
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable is not set.")


# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to Image to PDF Bot!\n\n"
        "📷 Send me any photo and I'll convert it into a PDF.\n\n"
        "Commands:\n"
        "/start - Welcome message\n"
        "/help - How to use this bot"
    )


# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 How to use:\n\n"
        "1. Send me a photo.\n"
        "2. Wait a few seconds.\n"
        "3. I'll send you a PDF version of your image."
    )


# Convert photo to PDF
async def image_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        await update.message.reply_text("⏳ Converting your image...")

        photo = update.message.photo[-1]

        telegram_file = await context.bot.get_file(photo.file_id)

        image_path = f"{update.effective_user.id}.jpg"
        pdf_path = f"{update.effective_user.id}.pdf"

        await telegram_file.download_to_drive(image_path)

        with open(pdf_path, "wb") as pdf_file:
            pdf_file.write(img2pdf.convert(image_path))

        with open(pdf_path, "rb") as pdf:
            await update.message.reply_document(
                document=pdf,
                filename="converted.pdf"
            )

    except Exception as e:
        await update.message.reply_text(
            f"❌ An error occurred:\n{e}"
        )

    finally:
        if os.path.exists(image_path):
            os.remove(image_path)

        if os.path.exists(pdf_path):
            os.remove(pdf_path)


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.PHOTO, image_handler))

    print("🤖 Image to PDF Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()