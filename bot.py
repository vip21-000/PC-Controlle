import os
from os import getenv
from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from dotenv import load_dotenv

load_dotenv()
TOKEN = getenv("TOKEN")
app = Application.builder().token(TOKEN).build()

def main_menu():
    keyboard = [
        [InlineKeyboardButton("💻 Програми", callback_data="programs")],
        [InlineKeyboardButton("⌨️ Виконати команду", callback_data="cmd")],
        [InlineKeyboardButton("🔴 Виключити ПК", callback_data="shutdown")]
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update, context):
    await update.message.reply_text(
        "Головне меню",
        reply_markup= main_menu()
    )

async def button_handler(update, context):
    query = update.callback_query
    await query.answer()
    if query.data == "programs":
        pass
    elif query.data == "shutdown":
        print("shutdown")
        #os.system("shutdown /s /t 1")
    elif query.data == "cmd":
        pass





app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.run_polling()