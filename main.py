from bot import bot

if __name__ == "__main__":
    print("🤖 Бот запущен на Render...")
    bot.polling(none_stop=True, interval=0.5)
