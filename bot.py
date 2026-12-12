import telebot
import os
import random
import threading
import time
from datetime import date, datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

# ⭐ ОСОБЕННЫЕ ДАТЫ
LOVE_DAY = date(2026, 9, 9)
START_DATE = date(2026, 12, 12)

# Ночные часы: с 23:00 до 9:00 бот НЕ пишет сам
SILENT_FROM = 23
SILENT_TO = 9

# Через сколько секунд тишины отправлять сообщение (30 минут)
AUTO_INTERVAL = 30 * 60

games = {}
user_states = {}
last_activity = {}
auto_care = {}
awaiting_bestday = {}  # ⭐ флаг: бот задал вопрос про лучший день и ждёт ответа


def get_next_phrase(chat_id, key, phrases):
    """Следующая фраза по кругу для конкретного пользователя."""
    if chat_id not in user_states:
        user_states[chat_id] = {}
    if key not in user_states[chat_id]:
        user_states[chat_id][key] = 0
    index = user_states[chat_id][key]
    phrase = phrases[index % len(phrases)]
    user_states[chat_id][key] += 1
    return phrase


# ⭐ Сообщения авто-заботы (идут по кругу)
AUTO_MESSAGES = [
    "Родной мой, ты не писал, а я всё думаю о тебе. Ты — моё солнышко. 💛",
    "Зайка мой, как ты там? Я скучаю по твоим сообщениям.
