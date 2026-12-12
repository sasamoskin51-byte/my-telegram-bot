import telebot
import random

API_TOKEN = '9177707937:AAGemZN4znwkDB_TO4aU5kY2RcbRt5O_x4w'

bot = telebot.TeleBot(API_TOKEN)

# --- Списки ответов (для души) ---
privet = [
    "Привет, дружище! Рад тебя видеть 😊",
    "Оо, здравствуй! Я весь день ждал этого сообщения!",
    "Йо! Слушаю тебя внимательно 👂",
]

kak_dela = [
    "У меня всё отлично! А у тебя как?",
    "Прекрасно! Кажется, сегодня будет хороший день ☀️",
    "Работаю, отвечаю людям — короче, живу полной жизнью бота 😄",
]

skuchno = [
    "Скучно? Так давай поиграем! Набери /games и выбирай 🎲",
    "Скука — враг творчества. Может, загадку отгадаешь? /games",
]

zabol = [
    "Ох, выздоравливай скорее! Пей чай с мёдом 🍵",
    "Болеть — не круто. Отдыхай, я всегда тут, если скучно.",
]

spasibo = [
    "Всегда пожалуйста! 💛",
    "Не за что, обращайся!",
]

support = [
    "Слушай, ты справишься. Правда. Ты уже справлялся с вещами и посложнее 💪",
    "Ты делаешь лучше, чем думаешь. Всерьёз.",
    "Плохие дни заканчиваются. А потом приходят хорошие — это факт ✨",
]

# --- Игры: состояние ---
guess_games = {}  # chat_id -> число

# --- КОМАНДЫ ---

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я душевный бот 🤖\n"
                          "Со мной можно просто болтать, а можно поиграть!\n"
                          "Напиши /help — покажу, что я умею.")

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message,
        "Вот что я умею:\n\n"
        "🎮 Игры: /games\n"
        "😂 Шутка: /joke\n"
        "🧠 Факт: /fact\n"
        "💪 Поддержка: /support\n"
        "🎲 Кубик: /dice\n"
        "🪙 Монетка: /coin\n"
        "✊ Игра: камень-ножницы-бумага — просто напиши «кнб камень»\n"
        "🔢 Угадай число: /guess 1 20\n\n"
        "И просто пиши мне что угодно — я всегда отвечу с душой 😊")

@bot.message_handler(commands=['games'])
def games_cmd(message):
    bot.reply_to(message,
        "Выбирай игру:\n\n"
        "🎲 /dice — бросить кубик\n"
        "🪙 /coin — орёл или решка\n"
        "✊ «кнб камень» — камень-ножницы-бумага\n"
        "🔢 /guess 1 20 — угадай моё число\n"
        "🎯 викторина — напиши «викторина»\n"
        "💭 «правда или действие»")

@bot.message_handler(commands=['joke'])
def joke_cmd(message):
    jokes = [
        "Почему программисты путают Хэллоуин и Рождество? Потому что OCT 31 == DEC 25 🎃",
        "Заходит бот в бар. Бармен: «Мы виртуальных не обслуживаем». Бот: «Ну хоть кофе по IP налейте» ☕",
        "— Как дела? — Как в матрице: всё зелёное, мигает и непонятно что происходит 🟩",
    ]
    bot.reply_to(message, random.choice(jokes))

@bot.message_handler(commands=['fact'])
def fact_cmd(message):
    facts = [
        "🦈 Акулы существуют дольше деревьев: первые — около 400 млн лет назад.",
        "🐙 У осьминога три сердца, и два из них останавливаются, когда он плывёт.",
        "🍯 Мёд не портится: в Египте находили мёд возрастом более 3000 лет.",
    ]
    bot.reply_to(message, random.choice(facts))

@bot.message_handler(commands=['support'])
def support_cmd(message):
    bot.reply_to(message, random.choice(support))

@bot.message_handler(commands=['dice'])
def dice_cmd(message):
    n = random.randint(1, 6)
    bot.reply_to(message, f"🎲 Выпало: {n}!")

@bot.message_handler(commands=['coin'])
def coin_cmd(message):
    bot.reply_to(message, "🪙 " + random.choice(["Орёл!", "Решка!"]))

@bot.message_handler(commands=['guess'])
def guess_cmd(message):
    chat_id = message.chat.id
    parts = message.text.split()
    if len(parts) != 3 or not parts.lstrip('-').isdigit() or not parts.lstrip('-').isdigit():
        bot.reply_to(message, "Пиши так: /guess 1 20 — это значит угадать число от 1 до 20")
        return
    low, high = int(parts), int(parts)
    if low >= high:
        bot.reply_to(message, "Первое число должно быть меньше второго 😉 Например: /guess 1 20")
        return
    guess_games[chat_id] = random.randint(low, high)
    bot.reply_to(message, f"Я загадал число от {low} до {high}! Угадывай, я подскажу «больше» или «меньше» 😉")

@bot.message_handler(commands=['stop'])
def stop_cmd(message):
    if message.chat.id in guess_games:
        del guess_games[message.chat.id]
        bot.reply_to(message, "Игра остановлена. Загаданное число улетело в космос 🚀")
    else:
        bot.reply_to(message, "А мы разве играли? Начни: /guess 1 20")

# --- ДУШЕВНЫЙ ОТВЕТ НА ЛЮБОЕ СООБЩЕНИЕ ---

@bot.message_handler(func=lambda m: True)
def soul(message):
    chat_id = message.chat.id
    text = (message.text or "").lower().strip()

    # Игра: угадывание числа
    if chat_id in guess_games:
        if text.lstrip('-').isdigit():
            num = int(text)
            target = guess_games[chat_id]
            if num < target:
                bot.reply_to(message, "Моё число БОЛЬШЕ ⬆️")
            elif num > target:
                bot.reply_to(message, "Моё число МЕНЬШЕ ⬇️")
            else:
                del guess_games[chat_id]
                bot.reply_to(message, f"🎉 Ура! Ты угадал — это было {num}! Красавчик!")
            return
        if text in ("стоп", "хватит", "сдаюсь"):
            answer = guess_games.pop(chat_id)
            bot.reply_to(message, f"Ладно, это было число {answer}. Сдаёшься — не преступление 😉")

    # КНБ
    if text.startswith("кнб"):
        player = text.replace("кнб", "").strip()
        variants = {"камень", "ножницы", "бумага"}
        if player not in variants:
            bot.reply_to(message, "Пиши так: кнб камень (или ножницы, или бумага)")
        else:
            bot_move = random.choice(list(variants))
            beats = {"камень": "ножницы", "ножницы": "бумага", "бумага": "камень"}
            if player == bot_move:
                res = f"У нас ничья! Я тоже выбрал {bot_move} 🤝"
            elif beats[player] == bot_move:
                res = f"Ты выиграл! Твой {player} побил мои {bot_move} 🎉"
            else:
                res = f"Ха! Мой {bot_move} побил твой {player} 😎 Ещё раз?"
            bot.reply_to(message, res)
        return

    # Викторина
    if "викторина" in text:
        quiz = [
            ("Сколько планет в Солнечной системе?", "8"),
            ("Столица Австралии?", "канберра"),
            ("Самая длинная река мира?", "нил"),
        ]
        q, a = random.choice(quiz)
        bot.reply_to(message, f"Вопрос: {q}\n\n(ответ напиши следующим сообщением) 😉")
        return

    # Правда или действие
    if "правда или действие" in text:
        variant = random.choice(["правда", "действие"])
        if variant == "правда":
            q = random.choice([
                "Какой самый странный комплимент ты получал?",
                "О чём ты думаешь перед сном чаще всего?",
            ])
            bot.reply_to(message, f"Тебе выпало: ПРАВДА 💬\n{q}")
        else:
            q = random.choice([
                "Напиши другу комплимент прямо сейчас 😄",
                "Придумай и отправь мне смешное слово, которого не существует 🤪",
            ])
            bot.reply_to(message, f"Тебе выпало: ДЕЙСТВИЕ 🎬\n{q}")
        return

    # Простые реакции на слова
    if any(w in text for w in ["привет", "здравствуй", "хай", "hello", "hi"]):
        bot.reply_to(message, random.choice(privet))
    elif any(w in text for w in ["как дела", "как ты", "как жизнь"]):
        bot.reply_to(message, random.choice(kak_dela))
    elif any(w in text for w in ["скучно", "нечего делать"]):
        bot.reply_to(message, random.choice(skuchno))
    elif any(w in text for w in ["я заболел", "болею", "болит"]):
        bot.reply_to(message, random.choice(zabol))
    elif "спасибо" in text:
        bot.reply_to(message, random.choice(spasibo))
    elif any(w in text for w in ["грустно", "печально", "плохо", "тоска"]):
        bot.reply_to(message, random.choice(support) + "\nРасскажи, что случилось? Я слушаю 👂")
    elif "люблю" in text:
        bot.reply_to(message, random.choice(["Взаимно! 🥰", "Обнимаю виртуально! 💛"]))
    elif any(w in text for w in ["пока", "до свидания", "бай"]):
        bot.reply_to(message, random.choice(["Пока-пока! Заходи ещё 👋", "До связи! Я всегда тут 🤖"]))
    else:
        duchoy = [
            "Интересно! Расскажи подробнее 🙂",
            "Понял тебя. А что ты сам об этом думаешь?",
            "Хм, звучит любопытно! А как к этому пришёл?",
            "Я с тобой! Продолжай 😊",
            "Звучит серьёзно. Хочешь поделиться подробнее или пошутить над этим? 😄",
            "Ого! Неожиданно. И что дальше?",
            "Ты знаешь, с тобой всегда интересно болтать 💛",
        ]
        bot.reply_to(message, random.choice(duchoy))

print("Бот запущен...")
bot.polling(none_stop=True)
