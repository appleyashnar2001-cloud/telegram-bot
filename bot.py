import os
import threading
from flask import Flask
import telebot

# Render loyihani o'chirib qo'ymasligi uchun orqafonda ishlaydigan kichik Web Server
app = Flask('')

@app.route('/')
def home():
    return "Bot yoniq!"

def run_server():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# Telegram botni sozlash
TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Salom! Men Render'da ishlayotgan Python botman! 👋")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Siz yozdingiz: {message.text}")

if __name__ == "__main__":
    t = threading.Thread(target=run_server)
    t.start()
    
    print("Bot ishga tushdi...")
    bot.infinity_polling()
