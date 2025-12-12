import logging
from telegram import Bot, Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
from telegram.utils.request import Request
from PIL import Image
import pytesseract
from io import BytesIO

# =============== YOUR TOKEN ================
BOT_TOKEN = "8508152303:AAE8MQQ9F2gHEbIulJz2HWiYSqC3vGi3CSY"

# =============== V2RAYN PROXY ================
# ✔ HTTP proxy → works without PySocks
# ✔ Default for V2RayN: 127.0.0.1:10809
proxy_url = "http://127.0.0.1:10809"

# =============== TESSERACT PATH ================
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# =============== LOGGING =====================
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# =============== HANDLERS =====================
def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "سلام! 👋\nبرای استخراج متن، عکس ارسال کن."
    )

def handle_image(update: Update, context: CallbackContext):
    try:
        file = update.message.photo[-1].get_file()
        img_bytes = file.download_as_bytearray()

        img = Image.open(BytesIO(img_bytes)).convert("RGB")

        text = pytesseract.image_to_string(
            img,
            lang="fas+eng",
            config="--oem 1 --psm 6"
        )

        if text.strip():
            update.message.reply_text("📝 متن استخراج شده:\n\n" + text)
        else:
            update.message.reply_text("❗ هیچ متنی پیدا نشد.")

    except Exception as e:
        update.message.reply_text("❌ خطا:\n" + str(e))

# =============== MAIN =========================
def main():
    # Use HTTP proxy → no PySocks needed
    req = Request(
        proxy_url=proxy_url,
        connect_timeout=20,
        read_timeout=20
    )

    bot = Bot(token=BOT_TOKEN, request=req)

    updater = Updater(bot=bot, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.photo, handle_image))

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()
