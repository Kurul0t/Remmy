from aiogram import Router, types, F, Bot
from keyboards import replyr, inliner
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from datetime import datetime


from handlers import note, ifer
from keyboards import calen, rozklad
from data.state import zmin_s, user_states, user_counters, ad, kli, user_data_ys, user_datas, but_sav, his, us_note, note_stat, stat_stat, us_plan

weekdays = ["понеділок", "вівторок", "середа",
            "четвер", "п'ятниця", "субота", "неділя"]

router = Router()
date_str = f"{datetime.now().day}/{datetime.now().month}/{
    datetime.now().year}"


@router.message(CommandStart())
async def start(message: Message):
    user_id = message.from_user.id
    if user_id not in stat_stat:
        stat_stat[user_id] = {}
    stat_stat[user_id] = message.from_user.username
    print(stat_stat[user_id])
    note_stat[user_id] = 0
    # note_stat[user_id] = False
    if user_id not in but_sav:
        but_sav[user_id] = {
            "buttons": ["➕"] * 8,
            "occupied": 0
        }
    await message.answer("Вітаю, мене звати Ремчик і я створений, щоб тобі допомагати\n\nФункції, які у мене вже доступні:\n-розклад НУЛП\n-календар\n-нотатник\n-плануальник\n-пощирення нотаткок друзям\n\nПереваги Remmy:\n-стабільність та швидкість\n-постійні оновлення та покращення", reply_markup=replyr.main)
    


    
    """if user_id not in his:
        his[user_id] = {
            "buttons":
                ['📅Календар',
                 '✍Нотатки',
                 '📋Розклад',
                 '☰'],
                "occupied": 0,
                "recent_buttons": [],
            "buttons1":
                ['Планувальник',
                 'Новинка',
                 'Новинка',
                 '🌐'],
                "occupied": 0,
                "recent_buttons": []
        }"""
    """button_row1 = [
        KeyboardButton(text=his[user_id]["buttons"][i]) for i in range(len(his[user_id]["buttons"]))
    ]
    button_row2 = [
        KeyboardButton(text=his[user_id]["buttons1"][i]) for i in range(len(his[user_id]["buttons1"]))
    ]

    button_row3 = [
        KeyboardButton(text=but_sav[user_id]["buttons"][i]) for i in range(8)
    ]"""
    """main = ReplyKeyboardMarkup(
        keyboard=[
            button_row1,
            button_row2
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder='Оберіть дію',
        selective=True
    )"""
ctbot = {}


@router.message(Command(commands=["calendar"]))
@router.message(F.text.lower().in_({"📅календар", "календар"}))
async def start_handler(message: Message):
    user_id = message.from_user.id

    now = datetime.now()
    date_str = f"{now.day}/{now.month}/{now.year}"
    date = datetime.strptime(date_str, "%d/%m/%Y")
    pl = ""
    closest_event_time = None  # Змінна для найближчого часу як datetime об'єкта
    ct = ""  # Змінна для форматованого тексту наступної події

    if user_id in us_plan and date_str in us_plan[user_id]:
        upcoming_events = {}

        for time_str, details in us_plan[user_id][date_str].items():
            try:
                # Формуємо повну дату та час події
                event_datetime = datetime.strptime(
                    f"{date_str} {time_str}", "%d/%m/%Y %H:%M")

                # Зберігаємо події, що відбудуться пізніше поточного моменту
                if event_datetime >= now:
                    upcoming_events[time_str] = details
                    # Якщо closest_event_time ще не встановлений або поточний event_datetime ближчий
                    if closest_event_time is None or event_datetime < closest_event_time:
                        closest_event_time = event_datetime
            except ValueError:
                # Ігноруємо помилки, якщо формат часу або дати невірний
                continue

        # Виводимо найближчий час події, якщо він існує
        if closest_event_time:
            ct = f"\n⏰Наступна подія о {closest_event_time.strftime('%H:%M')}"
            ctbot[user_id] = ct
            print(ct)

        # Перевіряємо, чи є майбутні події для нагадування
        if upcoming_events:
            pl = "\n❗Не забудь, у тебе сьогодні є плани"
    # Формуємо підсумковий текст з повідомленням про плани і найближчою подією, якщо вона є
    calen_text = f"🌞Сьогодні {weekdays[date.weekday()]}, {date_str}{pl}{ct}"

    # Оновлення станів користувача
    # note_stat[user_id] = 0
    user_states[user_id] = "start"
    user_counters[user_id] = 0
    ad[user_id] = 0
    kli[user_id] = 0
    user_datas[user_id] = 0
    user_data_ys[user_id] = 0

    print(f"User ID: {user_id}, State: {user_states[user_id]}")

    zmin_s[user_id] = "calendar"

    # Відправка повідомлення з розкладом
    keyboard = calen.create_calendar_keyboard(None, None, 0, 0, user_id)
    await message.answer(f"{calen_text}", reply_markup=keyboard)

# @router.message(Command(commands=["roz"]))


@router.message(F.text.lower() == "📋розклад")
async def start_handler(message: Message):
    user_id = message.from_user.id
    # note_stat[user_id] = 0
    # note_stat[user_id] = False

    await message.answer("📋Розклад", reply_markup=inliner.rozk)


@router.message(F.text.lower() == "нулп")
async def start_handler(message: Message):
    user_id = message.from_user.id
    note_stat[user_id] = False
    await message.answer("Розклад НУЛП", reply_markup=inliner.rozk_lpnu)


@router.message(F.text.lower() == "✍нотатки")
async def start_handler(message: Message, bot: Bot):

    user_id = message.from_user.id
    note_stat[user_id] = 1
    if user_id not in us_note:
        # tek = "Жодних нотаток, хочеш створити першу?"
        await bot.send_message(user_id, "Жодних нотаток, хочеш створити першу?", reply_markup=inliner.not_inl)
    else:

        await bot.send_message(chat_id=user_id, text="Твої нотатки:", reply_markup=replyr.notuv)

        for key, value in list(us_note[user_id].items())[0:]:
            not_m = InlineKeyboardMarkup(
                inline_keyboard=[
                    [
                        InlineKeyboardButton(
                            text="Змін✏️", callback_data=f"cht_{key}"),
                        InlineKeyboardButton(
                            text="Вид🗑️", callback_data=f"dlt_{key}")

                    ],
                    [
                        InlineKeyboardButton(
                            text="Поширити📤", callback_data=f"send_{key}")
                    ]
                ]
            )
            formatted_notes = "\n".join(
                [f"\n{key}.  `{value}`"])
            await bot.send_message(chat_id=user_id, text=formatted_notes,  parse_mode="MARKDOWN", reply_markup=not_m)


@router.message(F.text.in_({"☰", "Головне меню☰"}))
async def start_handler(message: Message):
    user_id = message.from_user.id
    # note_stat[user_id] = 0
    if user_id not in his:
        his[user_id] = {
            "buttons":
                ['📅Календар',
                 '✍Нотатки',
                 '📋Розклад',
                 'Планувальник'],
                "occupied": 0,
                "recent_buttons": [],
            "buttons1":
                ['Планувальник',
                 'Новинка',
                 'Новинка',
                 '🌐'],
                "occupied": 0,
                "recent_buttons": []

        }
    button_row1 = [
        KeyboardButton(text=his[user_id]["buttons"][i]) for i in range(len(his[user_id]["buttons"]))
    ]

    button_row2 = [
        KeyboardButton(text='Початкове меню')
    ]

    """button_row3 = [
        KeyboardButton(text=but_sav[user_id]["buttons"][i]) for i in range(8)]"""

    main = ReplyKeyboardMarkup(
        keyboard=[
            button_row1,
            button_row2
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder='Оберіть дію',
        selective=True
    )
    await message.answer("Головне меню", reply_markup=main)


@router.message(F.text == "Додати➕")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    if user_id not in note_stat:
        note_stat[user_id] = {}
    if note_stat[user_id] == 1000:
        pass
    else:
        note_stat[user_id] = 1  # статус додавання нотатки
        await bot.send_message(user_id, "Записую✍")


@router.message(F.text.lower() == "початкове меню")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    await bot.send_message(user_id, "Початкове меню", reply_markup=replyr.main)


@router.message(F.text == "✏️")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    if user_id not in note_stat:
        note_stat[user_id] = {}
    if note_stat[user_id] == 1000:
        pass
    else:
        note_stat[user_id] = 2  # статус редагування нотатки
        await bot.send_message(user_id, "Який запис хочеш редагувати?(№)")


@router.message(F.text == "🗑️")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    if user_id not in note_stat:
        note_stat[user_id] = {}
    if note_stat[user_id] == 1000:
        pass
    else:
        note_stat[user_id] = 4  # статус видалення нотатки
        print(note_stat[user_id])
        await bot.send_message(user_id, "Видаляємо запис під номером..")


@router.message(F.text == "🔔")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    await bot.send_message(user_id, "Виникли якісь проблеми, або хочете запропонувати нові ідеї для розвитку нашого боту?\nВи зажди можете звернутися на нашу гарячу лінію)\n\nРозробник боту: @kurulot")


@router.message(F.text == "Зберегти")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    # note_stat[user_id] = 1
    t = "Твої нотатки:\n\n" + "1.  "+f"`{us_note[user_id][1]}`"
    await bot.send_message(chat_id=user_id, text=t, parse_mode="MARKDOWN")
    if len(us_note[user_id]) > 1:
        for key, value in list(us_note[user_id].items())[1:]:
            formatted_notes = "\n".join(
                [f"\n{key}.  `{value}`"])
            await bot.send_message(chat_id=user_id, text=formatted_notes,  parse_mode="MARKDOWN")
    await bot.send_message(chat_id=user_id, text="Обери дію", reply_markup=replyr.notuv)


@router.message(F.text == "Не зберегати")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    await note.create_note(user_id, message, bot)


@router.message(F.text == "Поширити")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    if user_id not in note_stat:
        note_stat[user_id] = {}
    if note_stat[user_id] == 1000:
        pass
    else:
        note_stat[user_id] = 6  # статус поширення нотатки
        await bot.send_message(user_id, "Який запис хочеш поширити?(№)")

"""InlineKeyboardButton(
    text="Змінити✍", callback_data=f"ch_{i}"),"""


# @router.message(F.text.in_({"☰", ""}))
@router.message(F.text.lower().in_({"планувальник", "події сьогодні", "події на цей день"}))
async def start_handler(message: Message, bot: Bot):

    user_id = message.from_user.id
    text = message.text.lower()
    # note_stat[user_id] = 101
    await ifer.send_plans_for_today(user_id, bot)
    if text == "планувальник":
        note_stat[user_id] = 101
        await bot.send_message(user_id, "Обери дію", reply_markup=replyr.pl_d)
    elif text == "події сьогодні":
        await bot.send_message(user_id, "Обери дію", reply_markup=replyr.knop)
    elif text == "події на цей день" and note_stat[user_id] == 102:
        await bot.send_message(user_id, "Обери дію", reply_markup=replyr.knop)
    elif text == "події на цей день" and note_stat[user_id] == 103:
        await bot.send_message(user_id, "Обери дію", reply_markup=replyr.knop)


@router.message(F.text == "Додати")
async def start_handler(message: Message, bot: Bot):
    user_id = message.from_user.id
    # if note_stat[user_id] == 101:
    print("статус", note_stat[user_id])
    await bot.send_message(user_id, text="""напиши час, коли все відбудеться, назву події, місце(за бажанням) і опис, якщо потрібно\n Пункти можна міняти місцями, головне дотримуватися деяких правил: \nЧас писати у форматі #гг:хв \nНазву у #" "\nПеред описом поставити знак '#?'\nПеред місцем постав знак '#!'""")
