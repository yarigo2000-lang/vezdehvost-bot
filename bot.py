import telebot
from telebot import types
import html

TOKEN = '8392333567:AAFxLuE5MnIbjoPiuF2FY0QYnRtkwMh6pWk'
ADMIN_ID = 1336791603

if TOKEN == 'ТВОЙ_ТОКЕН_ОТ_BOTFATHER' or ADMIN_ID == 123456789:
    print("⚠️ ВНИМАНИЕ: Не забудьте заменить TOKEN и ADMIN_ID в коде!")

bot = telebot.TeleBot(TOKEN)
user_states = {}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("❓ Задать вопрос")
    btn2 = types.KeyboardButton("⭐ Оставить отзыв")
    btn3 = types.KeyboardButton("📍 Наши магазины")
    btn4 = types.KeyboardButton("❓ FAQ")
    markup.add(btn1, btn2, btn3, btn4)
    
    bot.send_message(
        message.chat.id, 
        "Привет! Я бот-помощник магазина Везде Хвост.\n\n"
        "Выберите, что вы хотите сделать:", 
        reply_markup=markup
    )

@bot.message_handler(content_types=['text', 'photo'])
def handle_message(message):
    chat_id = message.chat.id
    text = message.text
    
    if text is None:
        text = ""
    
    # Кнопка "Наши магазины"
    if text == "📍 Наши магазины":
        shops_text = (
            "🌐 **Наш сайт:** https://vezdehvost.ru\n\n"
            "📌 **Наши магазины в Санкт-Петербурге:**\n\n"
            " Областная 1 — 8 931 300 4780\n"
            " Каштановая 2 — 8 931 300 5470\n"
            " Дыбенко 6к2 — 8 931 300 5260\n"
            " Среднерогатская 20 — 8 931 300 4970\n"
            " Среднерогатская 16к4 — 8 931 300 3280\n"
            " Предпортовый 15 — 8 931 300 0730\n"
            " Русановская 18к4 — 8 931 300 1840\n"
            " Ленсоветовский 23 — 8 931 300 4910\n"
            " Муринская 16к1 — 8 931 300 5190\n"
            " Солидарности 14к1 — 8 931 300 9150\n"
            " Муринская 25к1 — 8 931 300 2140\n"
            " Южное 55к1 — 8 931 300 9260\n"
            " Школьная 17 — 8 931 300 1190\n"
            " Фарфоровская 3к1 — 8 931 300 4320\n"
            " Обуховской обороны 229/7 — 8 931 300 5782\n"
            " Коломяжский 13к2 — 8 931 630 0335\n"
            " Воронцовский 20к1 — 8 931 300 5235\n"
            " Тихая 5к1 — 8 931 630 7520\n"
            " Интернет на Т5 — 8 931 630 0401\n"
            " Дальневосточный 25к1 — 8 931 300 2815\n"
            " Пражская 4 — 8 931 300 4770\n"
            " Савушкина 128 — 8 931 300 7680\n"
            " Строителей 5 — 8 931 300 6765\n"
            " Муринская 31к3 — 8 931 300 4660\n"
            " Бадаева — 8 921 942 0058\n"
            " Пятилеток — 8 981 746 7053\n"
            " Кржижановского — 8 911 982 2868\n"
            " Латышских стрелков — 8 911 033 1262\n\n"
            "⏰ **Режим работы:** 10:00 - 21:00"
        )
        bot.send_message(chat_id, shops_text, parse_mode='Markdown')
        return
    
    # Кнопка "FAQ"
    if text == "❓ FAQ":
        faq_markup = types.InlineKeyboardMarkup(row_width=1)
        faq_markup.add(
            types.InlineKeyboardButton("💳 Оплата", callback_data='faq_payment'),
            types.InlineKeyboardButton("🔄 Возврат", callback_data='faq_return')
        )
        
        bot.send_message(
            chat_id,
            "Выберите тему:",
            reply_markup=faq_markup
        )
        return
    
    if text in ["❓ Задать вопрос", "⭐ Оставить отзыв"]:
        user_states[chat_id] = 'question' if text == "❓ Задать вопрос" else 'review'
        bot.send_message(
            chat_id,
            "  Напишите ваше сообщение.\n\n"
            "💡 Можете прикрепить фото \n"
            "↩️ Для возврата в меню нажмите /start",
            reply_markup=types.ReplyKeyboardRemove()
        )
        return
    
    if chat_id in user_states:
        try:
            state = user_states[chat_id]
            user_name = (
                message.from_user.username or 
                message.from_user.first_name or 
                "Анонимный пользователь"
            )
            
            emoji = "❓" if state == 'question' else "⭐"
            type_name = "Вопрос" if state == 'question' else "Отзыв"
            
            if message.photo:
                user_text = message.caption if message.caption else "📷 Фото без описания"
            else:
                user_text = message.text if message.text else "📎 Вложение"
            
            safe_user_text = html.escape(user_text)
            safe_user_name = html.escape(str(user_name))
            
            admin_text = (
                f"{emoji} <b>{type_name}</b>\n\n"
                f"👤 <b>От:</b> @{safe_user_name} (ID: <code>{message.from_user.id}</code>)\n"
                f"📝 <b>Текст:</b>\n{safe_user_text}"
            )
            
            if message.photo:
                file_id = message.photo[-1].file_id
                bot.send_photo(ADMIN_ID, file_id, admin_text, parse_mode='HTML')
            else:
                bot.send_message(ADMIN_ID, admin_text, parse_mode='HTML')
            
            bot.send_message(
                chat_id,
                f"✅ {type_name} отправлен!\n\n"
                "Мы ответим в ближайшее время 🙏\n"
                "Нажмите /start для нового выбора",
                reply_markup=types.ReplyKeyboardRemove()
            )
            
            del user_states[chat_id]
            
        except Exception as e:
            print(f"Ошибка: {e}")
            bot.send_message(chat_id, "⚠️ Произошла ошибка. Попробуйте ещё раз или нажмите /start")
        return
    
    bot.send_message(
        chat_id,
        "Пожалуйста, выберите действие из меню 👇",
        reply_markup=types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2).add(
            types.KeyboardButton("❓ Задать вопрос"),
            types.KeyboardButton("⭐ Оставить отзыв"),
            types.KeyboardButton("📍 Наши магазины"),
            types.KeyboardButton("❓ FAQ")
        )
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith('faq_'))
def faq_handler(call):
    faq_answers = {
        'faq_payment': "💳 **Оплата:**\n• Наличные при получении\n• Карта онлайн\n• Безналичный расчёт",
        'faq_return': "🔄 **Возврат:**\n• В течение 14 дней\n• Товар в оригинальной упаковке\n• Чек обязателен"
    }
    
    answer = faq_answers.get(call.data, "ℹ️ Информация обновляется...")
    bot.send_message(call.message.chat.id, answer, parse_mode='Markdown')
    bot.answer_callback_query(call.id)

if __name__ == "__main__":
    print("🤖 Бот запущен... Нажмите Ctrl+C для остановки")
    try:
        bot.polling(none_stop=True, interval=0.5)
    except KeyboardInterrupt:
        print("\n👋 Бот остановлен пользователем")
    except Exception as e:
        print(f"❌ Критическая ошибка: {e}")