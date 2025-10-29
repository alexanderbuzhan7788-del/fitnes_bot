import telebot
from telebot import types
from datetime import datetime
import random

TOKEN = "8262113381:AAEqmZRqemVubbSiRgEtFmFpic18EoEXiNU"
bot = telebot.TeleBot(TOKEN)

users = {}

weekly_plan = {
    "Понедельник":    "Грудь + трицепс",
    "Вторник":        "Спина + бицепс",
    "Среда":          "Ноги + плечи",
    "Четверг":        "Кардио + пресс",
    "Пятница":        "Фуллбоди (всё тело)",
    "Суббота":        "Растяжка / восстановление",
    "Воскресенье":    "Отдых"
}

weekly_ration = {
    "Понедельник":    "Овсянка + яйца, курица с рисом, творог",
    "Вторник":        "Йогурт без сахара, рыба с гречкой, творог и ягоды",
    "Среда":          "Омлет + овощи, индейка + киноа, салат",
    "Четверг":        "Творог + орехи, куриная грудка + рис, овощи",
    "Пятница":        "Овсянка + банан, тунец + салат, омлет",
    "Суббота":        "Яйца + авокадо, стейк + рис, творог и огурцы",
    "Воскресенье":    "Йогурт без сахара, рыба с гречкой, творог и ягоды"
}

def format_week_dict(data: dict, title: str) -> str:
    lines = [f"📅 {title}:"]
    for day, txt in data.items():
        lines.append(f"• {day}: {txt}")
    return "\n".join(lines)

def main_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(
        types.KeyboardButton("План"),
        types.KeyboardButton("Рацион"),
    )
    kb.row(
        types.KeyboardButton("Отметить тренировку"),
        types.KeyboardButton("Моя история"),
    )
    kb.row(types.KeyboardButton("Мотивация"))
    return kb

@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    text = (
        "🏋 Привет! Я фитнес-бот.\n"
        "Вот что я могу:\n"
        "• План — показать план тренировок на неделю\n"
        "• Рацион — питание на неделю\n"
        "• Отметить тренировку — я запомню, что ты занимался сегодня\n"
        "• Моя история — покажу твои тренировки\n"
        "• Мотивация — чтобы не сдулся\n\n"
        "Выбери кнопку 👇"
    )
    bot.send_message(chat_id, text, reply_markup=main_keyboard())

@bot.message_handler(func=lambda m: m.text == "План")
def handle_plan(message):
    bot.send_message(message.chat.id, format_week_dict(weekly_plan, "План тренировок на неделю"))

@bot.message_handler(func=lambda m: m.text == "Рацион")
def handle_ration(message):
    bot.send_message(message.chat.id, format_week_dict(weekly_ration, "Рацион питания на неделю"))

@bot.message_handler(func=lambda m: m.text == "Отметить тренировку")
def handle_mark_progress(message):
    chat_id = message.chat.id
    today = datetime.now().strftime("%d.%m.%Y")
    users.setdefault(chat_id, {"progress": []})
    users[chat_id]["progress"].append(today)
    bot.send_message(chat_id, f"✅ Записал, что ты тренировался {today}. Красавчик!")

@bot.message_handler(func=lambda m: m.text == "Моя история")
def handle_history(message):
    chat_id = message.chat.id
    if chat_id not in users or not users[chat_id]["progress"]:
        bot.send_message(chat_id, "Пока нет записанных тренировок.\nПосле занятия жми «Отметить тренировку».")
        return
    history = users[chat_id]["progress"]
    total = len(history)
    last_dates = history[-5:]
    reply_lines = ["📊 Твоя статистика:", f"Всего тренировок: {total}", "Последние занятия:"]
    reply_lines += [f"• {d}" for d in last_dates]
    bot.send_message(chat_id, "\n".join(reply_lines))

@bot.message_handler(func=lambda m: m.text == "Мотивация")
def handle_motivation(message):
    quotes = [
        "Сегодняшняя боль = завтрашняя форма.",
        "Ты не обязан быть идеальным. Ты обязан быть лучше, чем вчера.",
        "Тело не сдаётся. Сдаётся голова. Не слушай её.",
        "Ты уже начал. Не бросай сейчас."
    ]
    bot.send_message(message.chat.id, random.choice(quotes))

@bot.message_handler(func=lambda m: True)
def fallback(message):
    bot.send_message(message.chat.id, "Выбери действие с кнопок ниже 👇", reply_markup=main_keyboard())

if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling(skip_pending=True)

