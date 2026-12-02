
import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

keyboard = [
    ["🖼️ ছবি দেখার কাজ"],
    ["❓ প্রশ্নের উত্তর", "📝 ছোট সার্ভে"],
    ["📋 কাজের নিয়ম"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🇧🇩 স্বাগতম DailyTask BD-তে!\n\n"
        "ঘরে বসে অনলাইন কাজ শিখুন এবং নিরাপদ কাজের তথ্য পান।\n\n"
        "নিচের মেনু থেকে আপনার পছন্দের অপশন বেছে নিন।",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🖼️ ছবি দেখার কাজ":
        await update.message.reply_text(
            "🖼️ ছবি দেখার কাজ\n\n"
            "এখানে শিগগিরই অনুমোদিত কাজের তথ্য দেওয়া হবে।"
        )

    elif text == "❓ প্রশ্নের উত্তর":
        await update.message.reply_text(
            "❓ প্রশ্নের উত্তর\n\n"
            "এখানে সাধারণ জ্ঞান ও শিক্ষামূলক প্রশ্ন থাকবে।"
        )

    elif text == "📝 ছোট সার্ভে":
        await update.message.reply_text(
            "📝 ছোট সার্ভে\n\n"
            "এখানে বৈধ সার্ভের তথ্য দেওয়া হবে।"
        )

    elif text == "📋 কাজের নিয়ম":
        await update.message.reply_text(
            "📋 DailyTask BD-এর নিয়ম:\n\n"
            "১. কোনো কাজের জন্য আগাম টাকা দেবেন না।\n"
            "২. OTP বা পাসওয়ার্ড কাউকে দেবেন না।\n"
            "৩. ভুয়া আয়ের প্রতিশ্রুতিতে বিশ্বাস করবেন না।\n"
            "৪. কাজের শর্ত ভালোভাবে পড়বেন।"
        )

    else:
        await update.message.reply_text(
            "অনুগ্রহ করে নিচের মেনু থেকে একটি অপশন বেছে নিন।"
        )

def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("BOT_TOKEN সেট করা হয়নি!")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle)
    )

    print("DailyTask BD Bot is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
