import re
from aiogram import Router, types, F, Bot
from keyboards import replyr, inliner, rozklad
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ContentType, InlineKeyboardButton, InlineKeyboardMarkup
from datetime import datetime
from collections import OrderedDict
from aiogram.enums import ParseMode
from data.state import us_note, note_stat, nomer_not, stat_stat, us_plan, seld, sett_rozkl


router = Router()
nom = {}
send_note_t = {}
vlas_nik = {}


@router.message(lambda message: message.content_type == ContentType.TEXT)
async def handle_text(message: Message, bot: Bot):
    user_id = message.from_user.id
    if user_id not in nom:
        nom[user_id] = {}
    # print("iouhf")
    if note_stat[user_id] == 1:  # Створення нотатки
        # print("good")
        await create_note(user_id, message, bot)
    elif note_stat[user_id] == 2:  # статус запам'ятовування нотатки для редагування
        await bot.send_message(user_id, "Редагування✍")
        note_stat[user_id] = 3  # статус для редагування нотатки
        nom[user_id] = message.text
        # print(nom[user_id])
    elif note_stat[user_id] == 3:
        await create_note(user_id, message, bot)
    elif note_stat[user_id] == 4:  # Статус видалення нотатки
        await bot.send_message(user_id, "Видаляю🗑️")
        nom[user_id] = message.text
        print(nom[user_id])
        await del_note(user_id, bot)
    elif note_stat[user_id] == 6:
        nom[user_id] = message.text
        note_stat[user_id] = 7
        await bot.send_message(user_id, "Надішли нік користувача, якому хочеш поширити запис\n Користувач повинен користуватися нашим ботом, щоб усе спрацювало)")
    elif note_stat[user_id] == 7:

        await send_note(user_id, message, bot)

    elif note_stat[user_id] == 101 or note_stat[user_id] == 102 or note_stat[user_id] == 103:
        await handle_plan(message, bot)

    elif note_stat[user_id] == 501:
        hours, minutes = await rozklad.next_rozk_sett(user_id, message, bot)
        result = len(sett_rozkl[user_id])
        sett_rozkl[user_id][result] = {
            'hor': hours, 'min': minutes}
        note_stat[user_id] = 502
        print("print")
        await bot.send_message(user_id, """напиши назву події, місце(за бажанням) і опис, якщо потрібно\n Пункти можна міняти місцями, головне дотримуватися деяких правил: \nНазву писати у форматі #" "\nПеред описом поставити знак '#?'\nПеред місцем постав знак '#!'""")
    elif note_stat[user_id] == 502:
        await rozklad.podiy_rozkl(message, bot)
chus = {}


async def create_note(user_id: int, message: types.Message, bot: Bot):
    print("user_id   ", user_id)
    if note_stat[user_id] == 8:

        print(send_note_t[user_id])
    else:
        note_text = message.text
        print(note_text)
    # print(note_stat[user_id])
    if user_id not in nomer_not:
        nomer_not[user_id] = {}

    if note_stat[user_id] == 1:
        if user_id not in chus:

            chus[user_id] = 1
        else:

            chus[user_id] += 1
        if user_id not in nomer_not:
            nomer_not[user_id] = {}
        nom[user_id] = chus[user_id]
        # nomer_not[user_id]=chus[user_id]
        if user_id not in us_note:
            us_note[user_id] = {}
            # textt = await format_text(note_text)
        # Збереження нотатки чи інша обробка
        await bot.send_message(user_id, f"Перевір, перш ніж зберегти: \n\n`{note_text}` ", parse_mode="MARKDOWN", reply_markup=inliner.craft)

        # new_index = len(us_note[user_id]) + 1
        us_note[user_id][chus[user_id]] = note_text
        nomer_not[user_id] = note_text
    elif note_stat[user_id] == 3:
        await bot.send_message(user_id, f"Перевір, перш ніж зберегти: \n\n`{note_text}` ", parse_mode="MARKDOWN", reply_markup=inliner.craft)

        us_note[user_id][int(nom[user_id])] = note_text
        # nomer_not[user_id]=note_text
        # nomer_not[user_id]=nom[user_id]
    elif note_stat[user_id] == 5:
        if chus[user_id] == 1:
            await bot.send_message(user_id, "Жодних нотаток, хочеш створити першу?", reply_markup=inliner.not_inl)
            del us_note[user_id][chus[user_id]]
            chus[user_id] -= 1
        else:
            del us_note[user_id][nom[user_id]]
            chus[user_id] -= 1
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

            """t = "Твої нотатки:\n\n" + "1.  "+f"`{us_note[user_id][1]}`"
            await bot.send_message(chat_id=user_id, text=t, parse_mode="MARKDOWN")
            if len(us_note[user_id]) > 1:
                for key, value in list(us_note[user_id].items())[1:]:
                    formatted_notes = "\n".join(
                        [f"\n{key}.  `{value}`"])
                    await bot.send_message(chat_id=user_id, text=formatted_notes,  parse_mode="MARKDOWN")
            await bot.send_message(chat_id=user_id, text="Обери дію", reply_markup=replyr.notuv)"""
    elif note_stat[user_id] == 8:
        if user_id not in chus:

            chus[user_id] = 1
        else:

            chus[user_id] += 1
        if user_id not in nomer_not:
            nomer_not[user_id] = {}
        nom[user_id] = chus[user_id]
        # nomer_not[user_id]=chus[user_id]
        if user_id not in us_note:
            us_note[user_id] = {}
        # new_index = len(us_note[user_id]) + 1
        us_note[user_id][chus[user_id]] = send_note_t[user_id]
        nomer_not[user_id] = send_note_t[user_id]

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

        """t = "Твої нотатки:\n" + "1.  "+f"`{us_note[user_id][1]}`"
        await bot.send_message(chat_id=user_id,  text=t, parse_mode="MARKDOWN")
        if len(us_note[user_id]) > 1:
            for key, value in list(us_note[user_id].items())[1:]:
                formatted_notes = "\n".join(
                    [f"\n{key}.  `{value}`"])
                await bot.send_message(chat_id=user_id, text=formatted_notes,  parse_mode="MARKDOWN")
        await bot.send_message(chat_id=user_id, text="Обери дію", reply_markup=replyr.notuv)"""
    note_stat[user_id] = 0


async def del_note(user_id: int, bot: Bot):
    # print("delling")
    selected_key = int(nom[user_id])
    # Перевіряємо, чи обраний ключ є у словнику
    if selected_key not in us_note.get(user_id, {}):
        await bot.send_message(user_id, "Я не знайшов цю нотатку((")

        # print("loos")  # Якщо ключ відсутній, нічого не робимо
    # print(f"{us_note[user_id]}")
    # Ітеруємо через ключі, починаючи з обраного
    keys = list(us_note[user_id].keys())
    for i in range(keys.index(selected_key), len(keys) - 1):
        # Переприсвоюємо значення наступного ключа поточному
        us_note[user_id][keys[i]] = us_note[user_id][keys[i + 1]]

    # Видаляємо останній ключ
    del us_note[user_id][keys[-1]]
    chus[user_id] -= 1
    print("print")
    # Формування тексту нотаток
    if us_note[user_id]:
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

        """t = "Твої нотатки:\n" + "1.  "+f"`{us_note[user_id][1]}`"
        await bot.send_message(chat_id=user_id,  text=t, parse_mode="MARKDOWN")
        if len(us_note[user_id]) > 1:
            for key, value in list(us_note[user_id].items())[1:]:
                formatted_notes = "\n".join(
                    [f"\n{key}.  `{value}`"])
                await bot.send_message(chat_id=user_id, text=formatted_notes,  parse_mode="MARKDOWN")
        await bot.send_message(chat_id=user_id, text="Обери дію", reply_markup=replyr.notuv)"""
    else:
        await bot.send_message(user_id, "Жодних нотаток, хочеш створити першу?", reply_markup=inliner.not_inl)
    note_stat[user_id] = 0


async def send_note(user_id: int, message: types.Message, bot: Bot):

    nik = message.text
    target_user_id = None
    print(nom[user_id])
    print(chus[user_id])
    print(us_note[user_id][int(nom[user_id])])
    print("юзер    ", message.from_user.username)
    if nik == "@"+message.from_user.username:
        await message.reply(f"Ха-ха, дуже смішно, Я знаю, що це твій нік")
    else:
        for key, value in stat_stat.items():
            print(f"{key}___{value}")
            valuen = "@"+value

            if valuen == nik:
                target_user_id = key
                break

        if target_user_id:
            if target_user_id not in vlas_nik:
                vlas_nik[target_user_id] = {}
            vlas_nik[target_user_id] = message.from_user.username
            if target_user_id not in send_note_t:
                send_note_t[target_user_id] = {}
            send_note_t[target_user_id] = us_note[user_id][int(nom[user_id])]
            print(send_note_t[target_user_id])
            print(target_user_id)
            try:
                # Надсилаємо повідомлення користувачу з відповідним User ID
                t = vlas_nik.get(target_user_id)
                await bot.send_message(target_user_id, text=f"На думку `@{t}` ця нотатка може бути для вас корисною:\n\n`{send_note_t[target_user_id]}`\n\nБажаєте додати цю нотатку до своїх?",  parse_mode="MARKDOWN", reply_markup=inliner.dod)
                await message.reply("Повідомлення успішно відправлено!")
            except Exception as e:
                await message.reply(f"Не вдалося надіслати повідомлення: {e}")
        else:
            await message.reply("Користувача з таким ніком не знайдено.")


async def parse_event(event_str):
    """Функція для розбору рядка події на окремі частини."""
    parts = event_str.split('\n')
    event_data = {}
    for part in parts:
        key, value = part.split(': ', 1)
        event_data[key.strip()] = value.strip()
    return event_data


datanel = f"{datetime.now().day}/{datetime.now().month}/{
    datetime.now().year}"


async def handle_plan(message: types.Message, bot: Bot):
    user_id = message.from_user.id
    text = message.text
    results = {}
    kno = None
    res = {}
    # Зберігаємо текст до ключа
    print(note_stat[user_id])
    # Регулярний вираз для формату часу
    time_pattern = r'(\d{2}:\d{2})'  # Формат часу
    ke = 0
    # Обробляємо текст по символах #
    for char in text.split('#'):
        if char.strip():  # Якщо частина не порожня
            ke += 1
            char = char.strip()
            # Перший символ після # визначає тип
            if char.startswith('!'):
                key = 'Місце'
                value = char[1:].strip()  # Зберігаємо текст після !
                results[key] = value
                res[ke] = key

            elif char.startswith('?'):
                key = 'Опис'
                value = char[1:].strip()  # Зберігаємо текст після ?
                results[key] = value
                res[ke] = key

            elif re.match(time_pattern, char):  # Якщо це формат часу
                key = 'Час'
                value = char.strip()  # Зберігаємо час
                results[key] = value
                res[ke] = key

            elif char.startswith('"'):  # Текст у лапках
                key = 'Назва'
                value = char.strip()  # Зберігаємо текст у лапках
                results[key] = value
                res[ke] = key

            else:
                if ke-1 in res:
                    # Якщо нічого не знайдено, можемо зберегти в current_text
                    key = res[ke-1]

                    results[key] += ' ' + char.strip()

    # Формуємо відповідь
    if results:
        missing_keys = []
        for required_key in ['Назва', 'Час']:
            if required_key not in results:
                missing_keys.append(required_key)

            if missing_keys:
                # Якщо обов'язкові поля відсутні, відправляємо відповідь про помилку
                response = f"Відсутній обов'язковий ключ: {
                    ', '.join(missing_keys)}"

            else:
                # Формуємо відповідь у необхідному порядку, якщо всі обов'язкові ключі є
                order = ['Назва', 'Час', 'Місце', 'Опис']
                response = "\n".join(
                    f"{key}: {results[key]}" for key in order if key in results)
        print(missing_keys)
    else:
        response = "Нічого не знайдено."

    """new_event_details = {
        'Назва': results.get('Назва', ''),
        'Місце': results.get('Місце', ''),
        'Опис': results.get('Опис', '')
    }"""

    print(results['Час'])
    event_time_str = results['Час']
    event_time = datetime.strptime(event_time_str, "%H:%M").time()
    now_time = datetime.now().time()
    print(event_time)

    if note_stat[user_id] == 101:
        # Переконуємося, що user_id існує в us_plan
        date_str = datanel
        if user_id not in us_plan:
            us_plan[user_id] = {}

        # Переконуємося, що date_str існує в us_plan[user_id]
        if date_str not in us_plan[user_id]:
            us_plan[user_id][date_str] = {}

        print("respons    ", us_plan[user_id][date_str])
        kno = replyr.pl_d

        if event_time < now_time:
            response = "Час події не може бути меншим за поточний."
            # await bot.send_message(user_id, text=f"{response}", reply_markup=kno)

    elif note_stat[user_id] == 102 or note_stat[user_id] == 103:
        date_str = f"{seld[user_id]}/{datetime.now().month}/{
            datetime.now().year}"
        if user_id not in us_plan:
            us_plan[user_id] = {}

        # Переконуємося, що date_str існує в us_plan[user_id]
        if date_str not in us_plan[user_id]:
            us_plan[user_id][date_str] = {}
        kno = replyr.pl_t
        print("respons    ", us_plan[user_id][date_str])

    if results['Час'] not in us_plan[user_id][date_str]:
        t = False
        for existing_time, existing_event_str in us_plan[user_id][date_str].items():
            existing_event = await parse_event(existing_event_str)
            # Перевірка на співпадіння усіх пунктів, крім часу
            if (existing_event.get('Назва') == results['Назва'] and
                existing_event.get('Місце') == results.get('Місце', '') and
                    existing_event.get('Опис') == results.get('Опис', '')):
                print("Такий захід вже існує з іншими часами.")
                # Захід не буде додано
                response = "Такий захід вже існує з іншими часами."
                t = True

                await bot.send_message(user_id, text=f"{response}", reply_markup=kno)
                break

        if not t:
            us_plan[user_id][date_str][results['Час']] = response
            # print(us_plan[user_id][date_str][results['Час']])
            us_plan[user_id][date_str] = OrderedDict(
                sorted(us_plan[user_id][date_str].items())
            )
            await message.reply("Подію додано до планувальника")
            await bot.send_message(user_id, text=f"Деталі нової події\n\n{response}", reply_markup=kno)
    elif results['Час'] in us_plan[user_id][date_str]:
        response = "Ти вже маєш плани на цей час"

        await bot.send_message(user_id, text=f"{response}", reply_markup=kno)
    print(response)

    # note_stat[user_id] = 0


async def del_plan(user_id: int, bot: Bot, tm: int, nom: int):
    # print("delling")
    selected_key = tm
    # Перевіряємо, чи обраний ключ є у словнику

    # print("loos")  # Якщо ключ відсутній, нічого не робимо
    # print(f"{us_note[user_id]}")
    # Ітеруємо через ключі, починаючи з обраного
    print(note_stat[user_id])
    if note_stat[user_id] == 101:
        print("видалив 101")
        day_str = datanel
        keys = list(us_plan[user_id][day_str].keys())
        for i in range(keys.index(selected_key), len(keys) - 1):
            # Переприсвоюємо значення наступного ключа поточному
            us_plan[user_id][day_str][keys[i]
                                      ] = us_plan[user_id][day_str][keys[i + 1]]
        # Видаляємо останній ключ
        del us_plan[user_id][day_str][keys[-1]]
    elif note_stat[user_id] == 102:
        print("видалив 102")
        day_str = f"{seld[user_id]}/{datetime.now().month}/{
            datetime.now().year}"
        keys = list(us_plan[user_id][day_str].keys())
        for i in range(keys.index(selected_key), len(keys) - 1):
            # Переприсвоюємо значення наступного ключа поточному
            us_plan[user_id][day_str][keys[i]
                                      ] = us_plan[user_id][day_str][keys[i + 1]]

        # Видаляємо останній ключ
        del us_plan[user_id][day_str][keys[-1]]
    # chus[user_id] -= 1
    print("print")
    # Формування тексту нотаток
    await bot.send_message(chat_id=user_id,  text="Подію було видалено")
