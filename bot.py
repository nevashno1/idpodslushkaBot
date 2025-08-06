import telebot

TOKEN = "7585415003:AAFVeI9wUMioNnEyA43Xi3-FMCKJtcSD4zE"  # токен
ADMIN_CHAT_ID = 7653257614  # chat_id

bot = telebot.TeleBot(TOKEN)

user_states = {}
post_counter = 0

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Используй /newpost для публикации или /deletepost для запроса на удаление.")

@bot.message_handler(commands=['newpost'])
def newpost(message):
    user_states[message.chat.id] = "waiting_post"
    bot.reply_to(message, "Отправь свой пост (текст/фото/видео). Он будет опубликован анонимно.")

@bot.message_handler(commands=['deletepost'])
def deletepost(message):
    user_states[message.chat.id] = "waiting_delete"
    bot.reply_to(message, "Укажи номер поста, который нужно удалить. Для удаления нужно, чтобы он набрал 10⭐.")

@bot.message_handler(content_types=['text', 'photo', 'video', 'document', 'animation'])
def handle_content(message):
    global post_counter
    state = user_states.get(message.chat.id)

    if state == "waiting_post":
        post_counter += 1
        bot.send_message(ADMIN_CHAT_ID, f"📢 Пост №{post_counter} (анонимно):")
        bot.copy_message(ADMIN_CHAT_ID, message.chat.id, message.message_id)
        bot.reply_to(message, f"Пост №{post_counter} отправлен!")

    elif state == "waiting_delete":
        bot.send_message(ADMIN_CHAT_ID, "❌ Запрос на удаление:")
        bot.copy_message(ADMIN_CHAT_ID, message.chat.id, message.message_id)
        bot.reply_to(message, "Запрос отправлен. Напоминаю: нужно 10⭐ для удаления.")

    user_states[message.chat.id] = None

print("Бот запущен!")
bot.polling(none_stop=True)
