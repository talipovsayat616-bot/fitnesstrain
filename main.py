import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

# Временное хранилище данных пользователей
user_data = {}

# --- Команда /start ---
@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(
        message.chat.id,
        "Привет! 💪 Я твой фитнес-тренер!\n"
        "Помогу подобрать индивидуальную программу тренировок.\n\n"
        "Давай начнём. Как тебя зовут?"
    )
    bot.register_next_step_handler(message, get_name)

def get_name(message):
    user_id = message.chat.id
    user_data[user_id] = {"name": message.text}
    bot.send_message(user_id, "Отлично, {}! Скажи, пожалуйста, сколько тебе лет?".format(message.text))
    bot.register_next_step_handler(message, get_age)

def get_age(message):
    user_id = message.chat.id
    try:
        age = int(message.text)
    except ValueError:
        bot.send_message(user_id, "Пожалуйста, введи возраст числом.")
        return bot.register_next_step_handler(message, get_age)
    user_data[user_id]["age"] = age
    bot.send_message(user_id, "Теперь выбери свою цель:\n1️⃣ Похудеть\n2️⃣ Набрать массу\n3️⃣ Поддерживать форму")
    bot.register_next_step_handler(message, get_goal)

def get_goal(message):
    user_id = message.chat.id
    text = message.text.strip().lower()
    if text in ["1", "похудеть"]:
        goal = "Похудение"
    elif text in ["2", "набрать массу", "массу"]:
        goal = "Набор массы"
    elif text in ["3", "поддерживать форму", "форма"]:
        goal = "Поддержание формы"
    else:
        bot.send_message(user_id, "Выбери 1, 2 или 3 🙂")
        return bot.register_next_step_handler(message, get_goal)

    user_data[user_id]["goal"] = goal
    bot.send_message(user_id, f"Цель: {goal}.\nТеперь скажи, где ты хочешь тренироваться — дома или в зале?")
    bot.register_next_step_handler(message, get_place)

def get_place(message):
    user_id = message.chat.id
    place = message.text.strip().lower()
    if place not in ["дома", "зал", "в зале"]:
        bot.send_message(user_id, "Напиши просто 'дома' или 'зал' 💪")
        return bot.register_next_step_handler(message, get_place)

    user_data[user_id]["place"] = "Дома" if place == "дома" else "В зале"

    plan = generate_plan(user_data[user_id])
    bot.send_message(user_id, plan)
    bot.send_message(user_id, "Хочешь, я буду присылать советы и напоминания? (да/нет)")
    bot.register_next_step_handler(message, finish_conversation)

def finish_conversation(message):
    if message.text.lower() in ["да", "конечно", "ага"]:
        bot.send_message(message.chat.id, "Отлично! Я добавлю тебя в список активных 💥")
    else:
        bot.send_message(message.chat.id, "Хорошо! Можешь вернуться ко мне в любое время 😊")

# --- Простая логика подбора программы ---
def generate_plan(data):
    name = data["name"]
    goal = data["goal"]
    place = data["place"]

    if goal == "Похудение":
        if place == "Дома":
            program = "Кардио 4 раза в неделю + лёгкие силовые. Пример: бег на месте, приседания, планка, выпады."
        else:
            program = "Тренировки в зале 4–5 раз в неделю: кардио 30 мин + круговая тренировка с лёгкими весами."
    elif goal == "Набор массы":
        if place == "Дома":
            program = "Отжимания, приседания, подтягивания (если есть турник). Питайся с профицитом калорий."
        else:
            program = "Силовые тренировки 4 раза в неделю: жим, тяга, присед. Прогрессия нагрузок — ключ к росту!"
    else:
        program = "3 раза в неделю — микс кардио и силовых. Следи за техникой и отдыхай не меньше 7 часов сна 😴"

    return f"Вот твоя персональная программа, {name}!\n\n🏋️‍♂️ {program}\n\nДержись курса и не сдавайся 💪"

# --- Запуск бота ---
bot.polling(non_stop=True)
