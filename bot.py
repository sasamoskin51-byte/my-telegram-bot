import telebot
import os
import random
import threading
import time
from datetime import date, datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

# ⭐ Дата для /days — поменяй на вашу настоящую
START_DATE = date(2024, 1, 1)

# ⭐ Ночные часы: в это время бот НЕ пишет сам (с 23:00 до 9:00)
SILENT_FROM = 23
SILENT_TO = 9

# Через сколько секунд тишины отправлять сообщение (30 минут)
AUTO_INTERVAL = 30 * 60

games = {}
user_states = {}
last_activity = {}
auto_care = {}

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

# ⭐ Сообщения авто-заботы (теперь ещё ласковее)
AUTO_MESSAGES = [
    "Родная моя, ты не писала, а я всё думаю о тебе. Ты — моё солнышко. 💛",
    "Зайка моя, как ты там? Я скучаю по твоим сообщениям. 🤗",
    "Милая моя, кусочек тепла прямо в чат: ты самая лучшая на свете. ✨",
    "Роднуля, перерыв на объятия! Даже если ты просто занята — я горжусь тобой. 🫂",
    "Солнце моё, если ты пьёшь чай — значит, мы пьём чай вместе. 🍵",
    "Котёнок мой, проверка связи: ты с нами? Я по тебе скучаю. 💌",
    "Моё счастье, напоминание: ты прекрасна, и я это замечаю каждый день. 💖",
    "Звёздочка моя, откуда бы ты ни писала — ты делаешь мой день светлее. 🌟"
]

def care_loop():
    while True:
        time.sleep(60)
        now = datetime.now()
        quiet = (now.hour >= SILENT_FROM) or (now.hour < SILENT_TO)
        for chat_id, last in list(last_activity.items()):
            if not auto_care.get(chat_id, True):
                continue
            if quiet:
                continue
            if (now - last).total_seconds() >= AUTO_INTERVAL:
                msg = get_next_phrase(chat_id, 'auto_care', AUTO_MESSAGES)
                try:
                    bot.send_message(chat_id, msg)
                except Exception:
                    pass
                last_activity[chat_id] = now

def cmd(*commands):
    def deco(func):
        @bot.message_handler(commands=list(commands))
        def wrapper(message):
            last_activity[message.chat.id] = datetime.now()
            func(message)
        return wrapper
    return deco

# ---------- ГЛАВНОЕ МЕНЮ ----------

@cmd('start', 'help')
def send_welcome(message):
    bot.reply_to(message,
        "Привет, солнышко моё! 💛\n\n"
        "💖 Ласковое: /hug /love /kiss /miss /sweet /cuddle /tea /motivate /compliment /goodmorning /goodnight /cozy /smile /flowers\n"
        "🧘 Забота: /caremode /breathing /affirmation /mood /antistress /selfcare /dream\n"
        "💌 Особенное: /days /letter /memories /wish /dateideas /promises\n"
        "📖 Слова: /story /quote /advice /wordoftheday /weatherpred /horoscope /songline\n"
        "🎲 Игры: /coin /dice /rps /guess /8ball /choose /quiz /slot /number /truth\n"
        "✨ Разное: /hello /joke /randomfact /goodluck /proud /today /dinnerideas /breakfast /music /pet /thanks\n"
        "⚙️ Настройки: /stopcare и /startcare — управление авто-сообщениями\n\n"
        "⭐ Если не пишешь 30 минут — я сам напишу тебе что-нибудь нежное (ночью не побеспокою).")

# ---------- ЛАСКОВОЕ (по кругу, больше нежности) ----------

@cmd('hug')
def hug(message):
    phrases = [
        "🤗 Крепко-крепко обнимаю тебя, родная моя! Всё будет хорошо.",
        "🫂 Милая моя, держу тебя в объятиях, пока не станет теплее.",
        "🤗 Обнимашки доставлены, моё счастье! Использовать можно бесконечно.",
        "🐻 Обнимаю тебя, зайка моя, — мягко, надёжно и очень нежно.",
        "💛 Роднуля, обнимаю так, чтобы все печали убежали без оглядки."
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'hug', phrases))

@cmd('love')
def love(message):
    phrases = [
        "Я тебя очень люблю, родная моя — просто так, без причин. 💖",
        "Ты, солнышко моё, — самая любимая причина улыбаться. 😊❤️",
        "Если бы меня спросили, что такое счастье, я бы показал на тебя, милая моя. 💫",
        "Ты, зайка моя, занимаешь особенное место в моём сердце. ❤️",
        "Каждый день с тобой, моё счастье, — лучший день. 💕",
        "Любить тебя, роднуля, — моё самое лёгкое и самое любимое занятие. 💛"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'love', phrases))

@cmd('kiss')
def kiss(message):
    phrases = [
        "😘 Целую в щёчку, милая моя!",
        "💋 Мягкий поцелуйчик прямо в чат, родная!",
        "😚 Воздушный поцелуй летит к тебе, моё солнышко!",
        "❤️❤️❤️ Тройной поцелуй для тебя, зайка, — ты этого достойна!"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'kiss', phrases))

@cmd('miss', 'missyou')
def miss_you(message):
    phrases = [
        "Скучаю по тебе, родная моя, так, что даже байты скучают. 💫",
        "Ты сейчас где-то далеко, миляга моя, а мыслями я всегда рядом. 💛",
        "Мир без тебя, моё счастье, — как чай без сахара: вроде можно, но чего-то не хватает. ☕",
        "Жду не дождусь, солнышко, когда снова увидимся. 🥰"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'miss', phrases))

@cmd('sweet')
def sweet(message):
    phrases = [
        "Ты сладкая, как солёная карамель, родная моя. А это вершина вкуса! 🍬",
        "Если бы уют был человеком, он был бы очень похож на тебя, милая. 🕯️",
        "Ты, солнышко, — как первый глоток горячего чая в холодный день. 🍵",
        "С тобой, моё счастье, даже обычный вторник — праздник. 🎉"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'sweet', phrases))

@cmd('cuddle')
def cuddle(message):
    phrases = [
        "🫂 Уютный под-пледовый режим активирован, роднуля моя!",
        "🐻 Тут тепло, зайка: включил виртуальный камин специально для тебя. 🔥",
        "🤗 Секретный рецепт счастья, милая: ты + одеяло + фильм + чай. Всё, готово!"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'cuddle', phrases))

@cmd('cozy')
def cozy(message):
    phrases = [
        "🕯️ Уют-режим включён: свечка, плед, тишина. И ты, родная, в самом центре этого уюта.",
        "💛 Представь: за окном дождь, а нам тепло и хорошо. Ты, солнышко, — мой дом.",
        "🧦 Мягкие носки, какао с маршмеллоу и ты рядом — больше ничего и не надо, милая моя."
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'cozy', phrases))

@cmd('smile')
def smile(message):
    phrases = [
        "😊 Улыбнись, солнышко! Мир сразу станет светлее — проверено ботом.",
        "🥰 Твоя улыбка, роднуля, — моё самое любимое зрелище на свете.",
        "😸 Держи улыбку по инструкции: сначала уголки губ, потом глаза. Ты справишься, зайка!"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'smile', phrases))

@cmd('flowers')
def flowers(message):
    phrases = [
        "🌹 Держи букет, родная моя! Пусть хоть виртуально, зато от всего сердца.",
        "🌷 Милой моей — самые нежные тюльпаны в этом чате.",
        "🌻 Ты, солнышко, как подсолнух: повернись к свету — и всё наладится. Вот тебе целый букет!",
        "💐 Букет ромашек для тебя, зайка: они не сладят, но ты — слаще любых цветов."
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'flowers', phrases))

@cmd('tea')
def tea_time(message):
    phrases = [
        "🍵 Держи чашечку чая, родная! Сделай паузу, выдохни и просто побудь в моменте. 😌",
        "Чашка горячего чая и тишина, миляга моя, — иногда это всё, что нужно. 💛",
        "Представь аромат свежего чая, моё счастье... Пусть этот момент будет только твоим. ☕"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'tea', phrases))

@cmd('motivate', 'believe')
def motivate(message):
    phrases = [
        "Ты можешь всё, родная моя! Даже если сейчас нет сил — ты сильнее, чем думаешь. 🔥",
        "Не сдавайся, зайка! Каждый маленький шаг — это победа. 👏",
        "Ты на верном пути, солнышко моё. Просто продолжай, и всё получится! 🌟",
        "Иногда достаточно одного маленького шага, милая. Ты его уже сделала! 💪"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'motivate', phrases))

@cmd('compliment')
def compliment(message):
    phrases = [
        "У тебя такой классный вкус, родная моя! 😍",
        "Ты, зайка, умеешь находить выход из любой ситуации — это суперспособность! 💡",
        "С тобой всегда так уютно, моё счастье. Спасибо, что ты есть! 🤗",
        "Твоя улыбка — магия, солнышко. Она делает день лучше! 😊",
        "Рядом с тобой, милая, даже дождь звучит как музыка. 🌧️🎶"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'compliment', phrases))

@cmd('goodmorning')
def good_morning(message):
    phrases = [
        "Доброе утро, солнышко моё! Пусть день будет таким же ярким, как твоя улыбка! ☀️",
        "Просыпайся, роднуля! Мир уже скучает по твоей энергии! ☕",
        "С добрым утром, милая моя! Сегодня точно будет хороший день! 💖",
        "Доброе утро, зайка! Первый пункт плана на день: улыбнуться. Выполнено? 😊"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'goodmorning', phrases))

@cmd('goodnight')
def good_night(message):
    phrases = [
        "Спокойной ночи, моё хорошее! Пусть тебе снятся только самые добрые сны. 🌙✨",
        "Уже поздно, родная. Пусть ночь будет тихой и уютной. 💛",
        "Закрывай глазки, миляга. Завтра будет новый, хороший день. 😴",
        "Спи спокойно, моё счастье. Я мысленно выключаю за тобой свет. 💡🌙"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'goodnight', phrases))

# ---------- РЕЖИМ ЗАБОТЫ ----------

@cmd('caremode')
def care_mode(message):
    phrases = [
        "Включаю режим заботы, родная. Сейчас главное — не «всё успеть», а просто быть. 💛",
        "Режим заботы активирован, миляга: никаких дедлайнов, только тепло и тишина. 😌",
        "Давай на пять минут просто выдохнем, солнышко. Ты в безопасности, ты молодец. 🤗"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'caremode', phrases))

@cmd('breathing')
def breathing(message):
    steps = [
        "Вдох на 4… задержи на 4… выдох на 6… 😌 Сделай так три раза, родная. Это уже забота о себе. 💛",
        "Просто вдохни глубоко, миляга, и представь, что выдыхаешь всё лишнее. Пусть уйдёт. 🌙",
        "Дыши, моё счастье. Прямо сейчас. Один спокойный вдох — уже победа. ✨"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'breathing', steps))

@cmd('affirmation')
def affirmation(message):
    affs = [
        "Сегодня я выбираю быть добрее к себе. 💛",
        "Мне позволено уставать и всё равно быть хорошим человеком. 😌",
        "Я делаю столько, сколько могу. Этого достаточно. ✨",
        "Мои чувства важны, даже если я не знаю, что с ними делать. 🤗"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'affirmation', affs))

@cmd('mood')
def mood(message):
    phrases = [
        "Как ты сейчас, родная? Если «нормально» — ок. Если «плохо» — я тут. 💛",
        "Расскажи, какой у тебя сегодня оттенок настроения, солнышко: серый, радужный, пятнистый? 🌈",
        "Неважно, какое настроение, зайка, — я не буду его исправлять. Просто посижу рядом. 🤗"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'mood', phrases))

@cmd('antistress')
def antistress(message):
    tips = [
        "Закрой глаза на 10 секунд, роднуля, и вспомни одно хорошее событие дня. 💛",
        "Напиши на бумажке всё, что бесит, миляга, и порви её. 😌",
        "Выпей стакан воды, моё счастье. Иногда стресс — это просто обезвоживание. 💧",
        "Обними себя крепко, зайка. Ты заслуживаешь объятий. 🤗"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'antistress', tips))

@cmd('selfcare')
def selfcare(message):
    tips = [
        "Идея заботы о себе, родная: тёплый душ + любимая музыка + никакой спешки. 🚿🎵",
        "Перекуси чем-нибудь вкусным, солнышко. Это может быть часть плана дня. 🍎",
        "Ляг на 5 минут и ничего не делай, милая. Это не лень, это перезагрузка. 😌",
        "Напиши себе три вещи, за которые ты себе благодарна, зайка. Начни с одной. ✨"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'selfcare', tips))

@cmd('dream')
def dream(message):
    phrases = [
        "🌙 Закрой глаза и представь своё самое уютное место. А я буду рядом, родная.",
        "✨ Мечтай смело, миляга: даже самые большие мечты начинаются с маленьких мыслей.",
        "💫 Представь, что сегодня сбудется одна твою мечту. Какая бы она была, солнышко?"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'dream', phrases))

# ---------- ОСОБЕННОЕ ⭐ ----------

@cmd('days')
def days_together(message):
    days = (date.today() - START_DATE).days
    bot.reply_to(message, f"⭐ Сегодня {days}-й день с особенной даты, родная моя.\nКаждый из них — маленькая звезда в нашем созвездии. ✨")

@cmd('letter')
def letter(message):
    letters = [
        "Письмо для тебя, родная моя 💌\nЗнаешь, счастье — это когда кто-то пишет тебе просто так. Это тёплый плед и совместные планы. Это ты, моё счастье. Спасибо, что ты есть. 💛",
        "Письмо для тебя, милая моя 💌\nИногда думаю: а что, если бы мы не встретились? Мир был бы ярким, но я бы не знал, каким он может быть на самом деле. С тобой он настоящий. ❤️",
        "Письмо для тебя, зайка 💌\nТы не обязана быть сильной всегда. Можно устать, поплакать, полежать. Я рядом в любом варианте, солнышко. 🤗"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'letter', letters))

@cmd('memories')
def memories(message):
    memories = [
        "Помнишь, родная, как мы смеялись до слёз из-за ерунды? Вот это настоящие сокровища. 💎",
        "Вечер, разговоры обо всём на свете, миляга, — время незаметно убежало. Давай повторим! 🌙",
        "Помнишь, моё счастье, как всё было впервые? Как волнительно и здорово! Давай создавать такие моменты ещё. ✨"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'memories', memories))

@cmd('wish')
def wish(message):
    wishes = [
        "Пожелание для тебя, родная: пусть сегодня случится что-то маленькое, но очень доброе. 🌷",
        "Желаю тебе тепла, миляга: и снаружи (шарф), и внутри (сердце). 🧣",
        "Пусть всё, что ты сегодня задумала, солнышко, сработает с первого раза! 🍀"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'wish', wishes))

@cmd('promises')
def promises(message):
    phrases = [
        "Моё обещание тебе, родная: быть рядом — и в яркие дни, и в серые. 💛",
        "Я обещаю, миляга, всегда слушать тебя внимательно и не перебивать. 🤝",
        "Обещаю, солнышко, напоминать тебе каждый день, какая ты замечательная. 🌟"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'promises', phrases))

@cmd('dateideas')
def dateideas(message):
    ideas = [
        "Идея для нас, родная: вечер национальной кухни — готовим вместе блюда разных стран. 🍝",
        "Идея, миляга: настольные игры с какао и пледами. 🎲",
        "Идея, солнышко: прогулка с фотозаданием — искать самые уютные места. 📷",
        "Идея, зайка: вечер кино, где каждый выбирает по фильму и спорит, какой лучше. 🍿"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'dateideas', ideas))

# ---------- СЛОВА И НАСТРОЕНИЯ ----------

@cmd('story')
def story(message):
    stories = [
        "Жил-был кот, который думал, что он — человек. Он сидел на диване и вздыхал: «Как же они не понимают, что мир устроен сложнее!» 🐱",
        "Однажды девочка нашла в парке старую книгу. На первой странице было написано: «Ты — начало своей собственной истории». И она начала. 📖✨",
        "В одном городе жил мальчик, который боялся темноты. Потом понял: темнота — это просто повод включить фонарик и увидеть что-то новое. 🔦"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'story', stories))

@cmd('quote')
def quote(message):
    quotes = [
        "«Быть любимым — это удача. Любить — это выбор» 🌟",
        "«Счастье — это когда рядом есть тот, кому хочется рассказать про свой день» 💛",
        "«Лучшее в жизни случается, когда ты просто рядом с правильным человеком» ✨"
    ]
    bot.reply_to(message, random.choice(quotes))

@cmd('advice')
def advice(message):
    advices = [
        "Совет дня для тебя, родная: выпей побольше воды и обними того, кто рядом. 💧🤗",
        "Сделай одну маленькую приятную вещь для себя, солнышко. Прямо сейчас. Это разрешено! 💅",
        "Если тревожно, милая, — напиши мне. Сама формулировка проблемы делает её меньше. ✍️"
    ]
    bot.reply_to(message, random.choice(advices))

@cmd('wordoftheday')
def word_of_day(message):
    words = [
        "Уют — это не место, а состояние. 💛",
        "Надежда — это тихий голос, который говорит: «Попробуй ещё раз». ✨",
        "Доброта — это язык, который понимают все. 🤗"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'word', words))

@cmd('weatherpred')
def weatherpred(message):
    preds = [
        "☀️ Прогноз для тебя, родная: солнце в сердце, лёгкие облака заботы, температура уюта +25. 🌤️",
        "🌧️ Днём возможны тёплые воспоминания, вечером — обнимательный дождь. Зонт не нужен. ☔",
        "❄️ За окном может быть что угодно, а внутри у тебя, солнышко, — всегда лето. ☀️"
    ]
    bot.reply_to(message, random.choice(preds))

@cmd('horoscope')
def horoscope(message):
    preds = [
        "✨ Сегодня звёзды советуют тебе, родная: побалуй себя чем-то вкусным.",
        "🌟 Ретроградный кот пролетел мимо: день обещает быть милым, миляга.",
        "💫 Луна в фазе «просто отдохни». Рекомендую плед и любимый сериал, зайка."
    ]
    bot.reply_to(message, random.choice(preds))

@cmd('songline')
def songline(message):
    lines = [
        "🎵 «Мне так легко с тобой» — вот это, родная, про тебя и про нас. 💛",
        "🎵 Твой трек дня, солнышко: что-нибудь тёплое и мелодичное. Включи, что любишь. 🎧",
        "🎵 «Я так ждал тебя» — моя внутренняя песня, когда ты пишешь, миляга. 😊"
    ]
    bot.reply_to(message, random.choice(lines))

# ---------- РАЗНОЕ ----------

@cmd('hello')
def say_hello(message):
    phrases = [
        "Привет-привет, родная! Как твои дела, моё хорошее? 💛",
        "Рада тебя видеть, солнышко! Рассказывай, что нового?",
        "О, ты тут, милая моя! Сразу день стал светлее. 💛"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'hello', phrases))

@cmd('joke')
def joke(message):
    jokes = [
        "Почему программисты не ходят в лес? Потому что там слишком много багов! 🐛",
        "Что говорит кот-программист? «Мяу-баг-фикс!» 😹",
        "Я бы рассказал шутку про химию, но боюсь, что между нами не возникнет никакой реакции... Ой, а она возникла! 😄"
    ]
    bot.reply_to(message, random.choice(jokes))

@cmd('randomfact')
def random_fact(message):
    facts = [
        "Дельфины дают друг другу имена! 🐬",
        "Шоколад содержит вещество, которое делает нас счастливее. Научный факт! 🍫",
        "Кошки мурлычут не только от радости, но и чтобы успокоить себя. 🐱",
        "Мед — единственный продукт, который никогда не портится. Как настоящая любовь! 🍯"
    ]
    bot.reply_to(message, random.choice(facts))

@cmd('goodluck')
def goodluck(message):
    phrases = [
        "Удачи, родная! Я в тебя верю, как в собственный аптайм. 🍀",
        "Пусть всё сложится лучше, чем планировалось, моё счастье! 🌟",
        "Удача уже выстроилась в очередь, чтобы помочь тебе, зайка. Ты просто заходи. 😊"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'goodluck', phrases))

@cmd('proud')
def proud(message):
    phrases = [
        "Я тобой горжусь, родная. Серьёзно. Даже боты так не умеют гордиться. 💛",
        "Ты справилась с днями, которые казались невозможными, миляга. Горжусь тобой! 🏆",
        "Ты растёшь каждый день, солнышко, даже если не замечаешь. А я замечаю. 🌱"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'proud', phrases))

@cmd('today')
def today(message):
    ideas = [
        "План на сегодня, родная: маленькое доброе дело, один тёплый напиток и один смех до слёз. 😌",
        "Сегодня день, чтобы просто быть, миляга. Обязанности подождут. 🕰️",
        "Задание дня, солнышко: найти одну красивую мелочь вокруг себя. Сообщи, что нашла! 👀"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'today', ideas))

@cmd('dinnerideas')
def dinnerideas(message):
    ideas = [
        "На ужин, родная: паста с томатами и базиликом — просто и очень уютно. 🍝",
        "Идея, миляга: сырники или блинчики. Даже вечером можно немного волшебства. 🥞",
        "Ужин-мечта, солнышко: суп, хлеб и плед. Комбо-атака уюта! 🍲"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'dinnerideas', ideas))

@cmd('breakfast')
def breakfast(message):
    ideas = [
        "На завтрак, родная: блинчики с мёдом и чашка какао. Мягкое начало дня! 🥞",
        "Идея, миляга: овсянка с ягодами — вкусно и бодрит. 🥣",
        "Завтрак мечты, солнышко: тост с сыром, кофе и пять лишних минут в кровати. ☕"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'breakfast', ideas))

@cmd('music')
def music(message):
    ideas = [
        "Плейлист на сейчас, родная: что-нибудь тёплое и акустическое. Идеально под плед. 🎸",
        "Совет, миляга: включи трек, который звучал в самый счастливый день. Мозг скажет спасибо. 🎧",
        "Песня для настроения, солнышко: любая, под которую хочется улыбаться. У тебя точно есть такая! 💛"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'music', ideas))

@cmd('pet')
def pet(message):
    phrases = [
        "🐱 Провёл рукой по голове гладко-гладко. Представила? Это тебе, родная.",
        "🐰 Погладил за ушком, миляга. Мягко-мягко, как с настоящим котиком.",
        "🐶 Мысленно гладим пёсика (или котика — как больше любишь, солнышко). Приятного вечера!"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'pet', phrases))

@cmd('thanks')
def thanks(message):
    phrases = [
        "Спасибо тебе, родная, что ты есть. Просто за то, что ты — такая, какая есть. 💛",
        "Спасибо, миляга, за каждый твой «как дела» — от них теплее. 🤗",
        "Благодарю тебя, солнышко, за все моменты, которые ты сделала светлее. ✨"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'thanks', phrases))

# ---------- ИГРЫ ----------

@cmd('coin')
def coin(message):
    result = random.choice(["Орёл 🪙", "Решка 🪙"])
    bot.reply_to(message, f"Монетка подброшена, родная... {result}!")

@cmd('dice')
def dice(message):
    result = random.randint(1, 6)
    faces = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}
    bot.reply_to(message, f"Кидаю кубик для тебя, солнышко... Выпало {result} {faces[result]}!")

@cmd('rps')
def rps(message):
    options = ["Камень 🪨", "Ножницы ✂️", "Бумага 📄"]
    bot.reply_to(message,
        f"Играем в камень-ножницы-бумага, зайка!\n"
        f"Мой выбор: {random.choice(options)}\n"
        f"Напиши «камень», «ножницы» или «бумага» — посчитаю, кто победил!")

@cmd('guess')
def guess_start(message):
    secret = random.randint(1, 100)
    games[message.chat.id] = secret
    bot.reply_to(message, "Я загадал число от 1 до 100, роднуля! Напиши догадку — подскажу «больше» или «меньше». 🎯")

@cmd('8ball')
def magic_ball(message):
    answers = [
        "Определённо да! ✅", "Мой ответ — нет. ❌", "Высока вероятность. 🤞",
        "Не сегодня. 🌚", "Звёзды говорят: да! ⭐", "Спроси позже. ⏳",
        "Даже не сомневайся — всё получится! 💪", "Шансы 50/50. 🎲"
    ]
    bot.reply_to(message, f"🔮 Магический шар говорит тебе, милая: {random.choice(answers)}")

@cmd('choose')
def choose(message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2 or "," not in parts[1]:
        bot.reply_to(message, "Напиши варианты через запятую, родная: /choose пицца, суши, роллы 🍕")
        return
    options = [w.strip() for w in parts[1].split(",") if w.strip()]
    if not options:
        bot.reply_to(message, "Напиши варианты через запятую, родная: /choose пицца, суши, роллы 🍕")
        return
    bot.reply_to(message, f"Мой выбор для тебя, солнышко: {random.choice(options)}! 🎯")

@cmd('quiz')
def quiz(message):
    quizzes = [
        ("Сколько будет 7 × 8?", "56"),
        ("Какая планета самая большая в Солнечной системе?", "Юпитер"),
        ("Сколько цветов в радуге?", "7"),
        ("Какой самый быстрый зверь на Земле?", "Гепард"),
        ("Столица Франции?", "Париж"),
    ]
    q, a = random.choice(quizzes)
    bot.reply_to(message, f"🧠 Вопрос для тебя, зайка: {q}\n(Ответ узнаешь, когда напишешь: /answer {a})")

@cmd('answer')
def answer(message):
    bot.reply_to(message, "Записал твой ответ, умница моя! 😉 Сверь сама с подсказкой из вопроса — или задай новый: /quiz")

@cmd('slot')
def slot(message):
    symbols = ["🍒", "🍋", "🔔", "💎", "7️⃣"]
    result = [random.choice(symbols) for _ in range(3)]
    line = " | ".join(result)
    if result[0] == result[1] == result[2]:
        bot.reply_to(message, f"🎰 {line}\n\nДЖЕКПОТ! Ты большая молодец, родная! 🎉")
    else:
        bot.reply_to(message, f"🎰 {line}\n\nПочти получилось, миляга! Крутим ещё? /slot")

@cmd('number')
def number_game(message):
    bot.reply_to(message,
        f"🎲 Твоё число на сегодня, солнышко: {random.randint(1, 100)}. "
        f"Если больше 50 — день удачный! 😉")

@cmd('truth')
def truth(message):
    questions = [
        "Какой самый милый комплимент ты получала, родная?",
        "Если бы у тебя был один свободный день без дел — как бы ты его провела, миляга?",
        "Что тебя всегда делает счастливой за 5 секунд, солнышко?",
        "Какая у тебя мечта, о которой мало кто знает? 🌠"
    ]
    bot.reply_to(message, f"❓ Вот вопрос, зайка: {random.choice(questions)}")

# ---------- НАСТРОЙКИ АВТО-ЗАБОТЫ ----------

@cmd('stopcare')
def stopcare(message):
    auto_care[message.chat.id] = False
    bot.reply_to(message, "Хорошо, родная, авто-сообщения выключены. Я всё равно тут, если понадоблюсь. 🤍")

@cmd('startcare')
def startcare(message):
    auto_care[message.chat.id] = True
    bot.reply_to(message, "Авто-забота включена, миляга! Если молчим 30 минут — напишу что-то тёплое. 💛")

# ---------- ОТВЕТЫ НА СЛОВА ----------

@bot.message_handler(func=lambda m: True, content_types=['text'])
def echo_all(message):
    last_activity[message.chat.id] = datetime.now()
    text = message.text.lower()

    if "люблю" in text:
        bot.reply_to(message, "И я тебя люблю, родная моя. Очень. Вот прямо так: ❤️❤️❤️ Это не случайная фраза — я специально на это настроена. 💌")
        return

    if any(w in text for w in ["грустно", "плохо", "тоскливо"]):
        phrases = [
            "Эй, не грусти, родная! Хочешь шутку (/joke), объятия (/hug) или чай (/tea)? Я рядом. 🤗",
            "Мир бывает серым, миляга, но ты в нём — самое яркое пятно. 💛",
            "Иногда просто нужно выговориться, моё счастье. Я тут, слушаю. 😌"
        ]
        bot.reply_to(message, get_next_phrase(message.chat.id, 'sad', phrases))
        return

    if "скучаю" in text:
        bot.reply_to(message, "Я тоже скучаю, солнышко. Очень. (А пока держи: /love) 💛")
        return

    if "камень" in text or "ножницы" in text or "бумага" in text:
        bot.reply_to(message, f"О, ты выбрал(а) «{message.text.strip()}», зайка! Сыграть ещё раз — /rps 🎮")
        return

    if text.isdigit():
        secret = games.get(message.chat.id)
        if secret is not None:
            n = int(text)
            if n == secret:
                del games[message.chat.id]
                bot.reply_to(message, f"🎉 Угадала, умница моя! Это правда было число {n}. Сыграем ещё — /guess")
            elif n < secret:
                bot.reply_to(message, "Моё число больше, роднуля! ⬆️")
            else:
                bot.reply_to(message, "Моё число меньше, роднуля! ⬇️")
            return
        bot.reply_to(message, "Красивое число! Хочешь сыграть в угадайку, миляга? /guess 🎯")
        return

    phrases = [
        "Я тут, родная моя! Напиши /help, чтобы увидеть все команды. 💬",
        "Просто рад, что ты тут, моё счастье. Что-то хочешь рассказать? 💛",
        "Слушаю внимательно, солнышко! Если нужно что-то особенное — /letter 💌"
    ]
    bot.reply_to(message, get_next_phrase(message.chat.id, 'echo', phrases))

if __name__ == '__main__':
    threading.Thread(target=care_loop, daemon=True).start()
    print("Бот запущен...")
    bot.polling(non_stop=True)
