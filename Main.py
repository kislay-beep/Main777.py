import time
from telegram import Bot

TOKEN = "8418028594:AAGkEU9RN90V3zGSkv1soQZ0Odlzk7hYvjc"
CHANNEL = "@@kislay777"

bot = Bot(token=TOKEN)

while True:
    bot.send_message(
        chat_id=CHANNEL,
        text="🔥 Ye message har 1 minute me aayega"
    )
    time.sleep(60)
  
