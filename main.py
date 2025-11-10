import telebot
import os

# 🔑 Токен твоего бота (позже вставишь его сюда)
TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(
        message.chat.id,
        "Привет! 💪 Я твой фитнес-тренер в Telegram!\n"
        "Пока я учусь, но уже готов помочь тебе начать.\n\n"
        "Напиши /help, чтобы узнать, что я умею."
    )

@bot.message_handler(commands=['help'])
def help_message(message):
    bot.send_message(
        message.chat.id,
        "Пока доступно:\n"
        "/start – начать\n"
        "/help – справка\n\n"
        "Скоро я научусь подбирать индивидуальные программы тренировок 💥"
    )

bot.polling(non_stop=True)