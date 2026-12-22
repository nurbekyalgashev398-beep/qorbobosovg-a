
import telebot
from telebot import types
import os

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 877284353

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    user = message.from_user

    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("🎁 Sovg‘a so‘rash")
    keyboard.add("👤 Mening profilim")

    bot.send_message(
        message.chat.id,
        "🎅 Qorboboning sovg‘alar olamiga xush kelibsiz!\n\n"
        "🎁 Sovg‘a so‘rash uchun tugmani bosing.",
        reply_markup=keyboard
    )

    if user.id != ADMIN_ID:
        bot.send_message(
            ADMIN_ID,
            f"🎄 Yangi mehmon!\n"
            f"Ism: {user.first_name}\n"
            f"Username: @{user.username or 'yo‘q'}\n"
            f"ID: {user.id}"
        )

@bot.message_handler(func=lambda m: m.text == "🎁 Sovg‘a so‘rash")
def gift(message):
    u = message.from_user
    bot.send_message(
        ADMIN_ID,
        f"🎁 Sovg‘a so‘rovi!\n"
        f"Ism: {u.first_name}\n"
        f"Username: @{u.username or 'yo‘q'}\n"
        f"ID: {u.id}"
    )
    bot.reply_to(message, "🎅 So‘rovingiz Qorboboga yetkazildi!")

@bot.message_handler(func=lambda m: m.text == "👤 Mening profilim")
def profile(message):
    u = message.from_user
    bot.send_message(
        message.chat.id,
        f"👤 Ism: {u.first_name}\n"
        f"🆔 ID: {u.id}\n"
        f"Username: @{u.username or 'yo‘q'}"
    )

bot.infinity_polling()
