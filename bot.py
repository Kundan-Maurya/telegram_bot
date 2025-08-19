# from telegram import Update
# from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
# import openai

# # 🔑 OpenAI API Key daalo
# openai.api_key = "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"

# # 🤖 Start command
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Hello! Main AI bot hoon. Mujhse kuch bhi poochho 😊")

# # 💬 Chat handler
# async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     user_msg = update.message.text
#     response = openai.ChatCompletion.create(
#         model="gpt-3.5-turbo",
#         messages=[{"role": "user", "content": user_msg}]
#     )
#     await update.message.reply_text(response["choices"][0]["message"]["content"])

# # 🔑 Telegram BotFather se mila token daalo
# app = Application.builder().token("8094807977:AAEX_YUjw6U7ndZv1nC_BktUoWinuFl5uHo").build()
# app.add_handler(CommandHandler("start", start))
# app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

# print("🤖 Bot is running...")
# app.run_polling()
# #

# from telegram import Update
# from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# # Start command
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Hello! Main AI bot hoon. Mujhse kuch bhi poochho 😊")

# # Normal text ka handler
# async def reply_to_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     user_message = update.message.text  

#     # Filhaal simple response
#     response = f"Tumne likha: {user_message}\nPar abhi main AI se connect nahi hoon 😅"
    
#     await update.message.reply_text(response)

# def main():
#     application = Application.builder().token("YOUR_BOT_TOKEN").build()

#     application.add_handler(CommandHandler("start", start))
#     application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_to_message))

#     print("Bot chal raha hai...")
#     application.run_polling()

# if __name__ == "__main__":
#     main()

# from telegram import Update
# from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
# from openai import OpenAI
# import os

# # Apna API key yahan paste karo
# os.environ["OPENAI_API_KEY"] = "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"

# client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

# # /start command
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Hello! Main AI bot hoon. Mujhse kuch bhi poochho 😊")

# # Normal message handler
# async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     user_message = update.message.text

#     # OpenAI se response
#     response = client.chat.completions.create(
#         model="gpt-4o-mini",   # chhota aur fast model
#         messages=[{"role": "user", "content": user_message}]
#     )

#     reply = response.choices[0].message.content
#     await update.message.reply_text(reply)

# def main():
#     app = Application.builder().token("8094807977:AAEX_YUjw6U7ndZv1nC_BktUoWinuFl5uHo").build()

#     app.add_handler(CommandHandler("start", start))
#     app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

#     print("Bot is running...")
#     app.run_polling()

# if __name__ == "__main__":
#     main()

# import os
# import google.generativeai as genai
# from telegram import Update
# from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
# import telebot

# BOT_TOKEN = "YAHAN_APNA_TELEGRAM_BOT_TOKEN_DALO"
# bot = telebot.TeleBot(BOT_TOKEN)

# @bot.message_handler(commands=['start'])
# def send_welcome(message):
#     print("Received /start command")  # Debug ke liye
#     bot.reply_to(message, "Hello! Bot chal raha hai ✅")

# print("Bot polling start ho raha hai...")  # Debug ke liye
# bot.infinity_polling()

# # Gemini API Key
# genai.configure(api_key="AIzaSyDjko-Vf3_x--h3Da_Ftm0xWsebX-PZ_h8")

# # Bot start function
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Hello! Main AI bot hoon (Google Gemini). Mujhse kuch bhi poochho 😊")

# # Function to handle messages
# async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     user_message = update.message.text

#     # Gemini response
#     model = genai.GenerativeModel("gemini-1.5-flash")
#     response = model.generate_content(user_message)

#     await update.message.reply_text(response.text)

# def main():
#     # Telegram Bot Token (jo BotFather ne diya tha)
#     application = Application.builder().token("8082425383:AAElutSv6V2miCW-2NfMF6qqg_VtBzWwxBA").build()

#     # Commands aur Messages handle karna
#     application.add_handler(CommandHandler("start", start))
#     application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

#     # Bot start karna
#     application.run_polling()

# if __name__ == "__main__":
#     main()


# import telebot
# import requests

# # ----------------- CONFIG -----------------
# TELEGRAM_BOT_TOKEN = "8082425383:AAElutSv6V2miCW-2NfMF6qqg_VtBzWwxBA"   # <- yaha apna Telegram bot token daalo
# GEMINI_API_KEY = "AIzaSyD9kn58A4SRWS2AkCmm7nEamFUK_0k_luY"           # <- yaha apna Gemini API key daalo
# # ------------------------------------------

# bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# # Gemini API endpoint
# GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=" + GEMINI_API_KEY


# def chat_with_gemini(user_message):
#     """Gemini API ko call karke reply return karega"""
#     headers = {"Content-Type": "application/json"}
#     data = {
#         "contents": [
#             {"parts": [{"text": user_message}]}
#         ]
#     }

#     response = requests.post(GEMINI_API_URL, headers=headers, json=data)

#     if response.status_code == 200:
#         res_json = response.json()
#         try:
#             return res_json["candidates"][0]["content"]["parts"][0]["text"]
#         except:
#             return "⚠️ Gemini se reply parse karne mein dikkat aayi."
#     else:
#         return f"❌ Error {response.status_code}: {response.text}"


# @bot.message_handler(func=lambda message: True)
# def handle_message(message):
#     user_text = message.text
#     bot.send_chat_action(message.chat.id, "typing")

#     reply = chat_with_gemini(user_text)
#     bot.reply_to(message, reply)


# print("🤖 Telegram AI Bot chal raha hai...")
# bot.infinity_polling()


# import telebot
# import requests

# TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
# GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
# MODEL = "gemini-1.5-pro-002"  # supported in Generative Language API

# bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)
# API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}"

# def chat(msg_text):
#     resp = requests.post(API_URL, json={"contents":[{"parts":[{"text":msg_text}]}]}, headers={"Content-Type":"application/json"})
#     if resp.ok:
#         return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
#     return f"Error {resp.status_code}: {resp.text}"

# @bot.message_handler(func=lambda m: True)
# def handle(m):
#     bot.reply_to(m, chat(m.text))

# bot.infinity_polling()



import telebot
import requests

# 🔹 Sirf yaha apna token aur Gemini API key paste karna hai
TELEGRAM_BOT_TOKEN = "8370505467:AAGtNGrx7XPlB6zr6Xt1a_vpBTprMKGuDiU"
GEMINI_API_KEY = "AIzaSyDjko-Vf3_x--h3Da_Ftm0xWsebX-PZ_h8"
MODEL = "gemini-1.5-flash"   # ya jo bhi model use karna hai

API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}"

# Telegram bot init
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

def chat_with_gemini(user_msg: str) -> str:
    """Gemini API se reply laata hai"""
    try:
        payload = {
            "contents": [
                {"parts": [{"text": user_msg}]}
            ]
        }
        headers = {"Content-Type": "application/json"}
        resp = requests.post(API_URL, json=payload, headers=headers, timeout=30)

        if resp.ok:
            data = resp.json()
            return data["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return f"⚠️ API Error {resp.status_code}: {resp.text}"

    except Exception as e:
        return f"❌ Error: {str(e)}"

# Message handler
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    reply = chat_with_gemini(message.text)
    bot.reply_to(message, reply)

print("✅ Bot is running... Press Ctrl+C to stop.")
bot.infinity_polling()
