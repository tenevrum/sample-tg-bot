import os
import telebot

token = os.getenv('TELEGRAM_TOKEN')
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message: telebot.types.Message):
    bot.reply_to(message, "Привет, как дела?")

@bot.message_handler(func=lambda message: True)
def echo_all(message: telebot.types.Message):
    bot.reply_to(message, message.text)

bot.infinity_polling()