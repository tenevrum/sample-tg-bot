import os
import telebot
import random

token = os.getenv('TELEGRAM_TOKEN')
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message: telebot.types.Message):
    bot.reply_to(message, "Привет, как дела?")

@bot.message_handler(commands=['d6'])
def send_d6(message: telebot.types.Message):
    bot.reply_to(message, random.randint(1, 6))

@bot.message_handler(commands=['plus'])
def send_plus(message: telebot.types.Message):
    n = random.randint(1, 1000)
    m = random.randint(1, 1000)
    bot.reply_to(message, str(n) + '+' + str(m) + '=' + str(n + m))

@bot.message_handler(func=lambda message: True)
def echo_all(message: telebot.types.Message):
    bot.reply_to(message, 'В вашем сообщении ' + str(len(message.text)) + ' символов!')

bot.infinity_polling()