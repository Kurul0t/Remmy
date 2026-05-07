from handlers import note
import asyncio
import re
from aiogram import Router, types, Bot
from aiogram.types import Message, CallbackQuery
from datetime import datetime
import calendar
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from handlers import ifer
from handlers.u_commands import ctbot, start_handler
from keyboards import calen, inliner, rozklad, replyr
from data.state import zmin_s, kli, ad, user_states, user_counters, user_data_ys, user_datas, roz_stut, spus_gro, gru, note_stat, us_note, us_plan, seld, set_ow_r, truv_diy, truv_per, sett_rozkl, will_actual, next_set_ow_r, day_of_week_sett_roz
router = Router()


last_callback_data = None
# clik = 0
callback_count1 = 0
# userin = 0

# Отримуємо день тижня (0 - понеділок, 6 - неділя)
weekdays = ["понеділок", "вівторок", "середа",
            "четвер", "п'ятниця", "субота", "неділя"]

# Повертаємо відповідний день тижня за індексом


@router.callback_query(lambda callback_query: callback_query.data.startswith("Cday_") or callback_query.data.startswith("daybef_") or callback_query.data.startswith("stut_") or callback_query.data in ["ignore", "current_day", "prev_month", "next_month", "add", "next_stut", "abolition", "cur"])
async def handle_callback(callback_query: types.CallbackQuery, bot: Bot):
    user_id = callback_query.from_user.id
    # note_stat[user_id] = False
    date_str = f"{datetime.now().day}/{datetime.now().month}/{
        datetime.now().year}"
    date = datetime.strptime(date_str, "%d/%m/%Y")
    pl = ""
    ct = ""

    if user_id in us_plan and date_str in us_plan[user_id]:
        pl = "\n❗Не забудь, у тебе сьогодні є плани"
        if user_id in ctbot:
            ct = ctbot[user_id]

    print(user_id)
    star = user_states[user_id]
    print("початок колбеків   ", star)

    print(f"Отримано callback_data: {callback_query.data}")
    if callback_query.data.startswith("Cday_"):
        # Отримуємо номер дня з callback_data

        selected_day = callback_query.data.split("_")[1]
        if ad[user_id] == 1:
            await bot.send_message(callback_query.from_user.id, f"Додати справу на {selected_day}/{datetime.now().month}/{
                datetime.now().year}")

            note_stat[user_id] = 103
            await bot.send_message(callback_query.from_user.id, """напиши час, коли все відбудеться, назву події, місце(за бажанням) і опис, якщо потрібно\n Пункти можна міняти місцями, головне дотримуватися деяких правил: \nЧас писати у форматі #гг:хв \nНазву у #" "\nПеред описом поставити знак '#?'\nПеред місцем постав знак '#!'""")
            if user_id not in seld:
                seld[user_id] = {}
            seld[user_id] = selected_day
            # await ifer.send_plans_for_today(user_id, bot)
        else:
            await bot.send_message(callback_query.from_user.id, f"Плани на {selected_day}/{datetime.now().month}/{
                datetime.now().year}")
            note_stat[user_id] = 102
            if user_id not in seld:
                seld[user_id] = {}
            seld[user_id] = selected_day
            await ifer.send_plans_for_today(user_id, bot)

    elif callback_query.data.startswith("daybef_"):
        pass
    elif callback_query.data == "ignore":
        await bot.send_message(callback_query.from_user.id, "Ігноровано")
    elif callback_query.data == "current_day":
        note_stat[user_id] = 101
        await ifer.send_plans_for_today(user_id, bot)

    userin = user_counters[user_id]
    #    ad.clear()
    print("star  ", star)

    user_states[user_id] = callback_query.data
    calen_text = f"🌞Сьогодні {weekdays[date.weekday()]}, {date_str}{pl}{ct}"
    if callback_query.data == "next_month":
        userin += 1
        if user_id not in user_datas:
            user_data = datetime.now().month
        else:
            user_data = user_datas[user_id]
        user_data += 1
        print("user_data", user_data)
        print("datetime.now().month", datetime.now().month)

        if user_data > 12:
            user_data -= 12
        print("!userin-  ", userin)

        CHUSLO = 0
        CHUSLO = datetime.now().month+userin-12
        print("CHUSLO", CHUSLO)
        if CHUSLO > 0:
            i = CHUSLO // 12
            print("i    ", i)
            if CHUSLO % 12 == 0:
                user_data_y = datetime.now().year+int(i)
            else:
                user_data_y = datetime.now().year+int(i)+1
            # user_data = datetime.now().month+userin
        elif CHUSLO <= 0:
            user_data_y = datetime.now().year
        """userin += 1
        if zmin_s[user_id] == 'calendar':
            userin = 1
        user_data = datetime.now().month+userin
        if userin == 0:

            user_data_y = datetime.now().year
        else:

            user_data_y = user_data_ys[user_id]
        n = user_data // 12
        m = user_data % 12
        if m == 0:
            m = 12
        print("user_data  ", user_data)
        print("n  ", n)
        if user_data > 12:
            user_data = m
            if user_data_y is None:  # Додано перевірку
                user_data_y = datetime.now().year
                user_data_y += (1 * n)
        print("user_data  ", user_data)

        print("userin+  ", userin)

        print("місяць1 ", user_data, user_data_y)"""
        # userin = callback_count

        user_datas[user_id] = user_data
        user_data_ys[user_id] = user_data_y
        # zber.append(userin)
        k = kli[user_id]
        print("user_data", user_data)
        keyboard = calen.create_calendar_keyboard(
            user_data, user_data_y, userin, k, user_id)
        user_counters[user_id] = userin
        # Оновлюємо повідомлення з новою клавіатурою
        await bot.edit_message_text(
            text=f"{calen_text}",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=keyboard)

    elif callback_query.data == "prev_month":
        userin -= 1
        user_data = user_datas[user_id]
        user_data -= 1
        if user_data < 1:
            user_data += 12
        print("!userin-  ", userin)
        if userin == -1:
            userin += 1
        print("userin-  ", userin)
        CHUSLO = 0
        CHUSLO = datetime.now().month+userin-12
        print("CHUSLO", CHUSLO)
        if CHUSLO > 0:
            i = CHUSLO // 12
            print("i    ", i)
            if CHUSLO % 12 == 0:
                user_data_y = datetime.now().year+int(i)
            else:
                user_data_y = datetime.now().year+int(i)+1
            # user_data = datetime.now().month+userin
        elif CHUSLO <= 0:
            user_data_y = datetime.now().year
        print("user_data", user_data)
        """if userin == 0:
            user_data_y = datetime.now().year
        else:
            user_data_y = user_data_ys[user_id]"""
        """n = user_data // 12
        m = user_data % 12
        if m == 0:
            m = 12
        # elif m > 0:
            # user_data -= 1
        if user_data > 12 and m == 12:
            # user_data = m
            user_data_y -= (1*n)
        elif user_data < datetime.now().month:
            user_data = datetime.now().month"""

        user_datas[user_id] = user_data
        user_data_ys[user_id] = user_data_y
        print("user_data_ys[user_id]", user_data_ys[user_id])
        k = kli[user_id]
        print("user_data", user_data)
        print("user_data_y", user_data_y)
        keyboard = calen.create_calendar_keyboard(
            user_data, user_data_y, userin, k, user_id)
        user_counters[user_id] = userin
        await bot.edit_message_text(
            text=f"{calen_text}",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=keyboard)

    elif callback_query.data == "add":
        # await bot.send_message(callback_query.from_user.id, "вибір мов")
        if ad[user_id] == 0:
            ad[user_id] = 1

        keyboard = calen.create_calendar_keyboard(
            user_datas[user_id], user_data_ys[user_id], userin, kli[user_id], user_id)

        await bot.edit_message_text(
            text=f"{calen_text}",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=keyboard)
    elif callback_query.data == "abolition":
        if ad[user_id] == 1:
            ad[user_id] = 0
        keyboard = calen.create_calendar_keyboard(
            user_datas[user_id], user_data_ys[user_id], userin, kli[user_id], user_id)
        await bot.edit_message_text(
            text=f"{calen_text}",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=keyboard)
    elif callback_query.data == "next_stut":
        clik = kli[user_id]
        if clik >= 0 and clik <= 2:
            clik += 1
        else:
            clik = 0
        kli[user_id] = clik
        print("clik ", clik)

        keyboard = calen.create_calendar_keyboard(
            user_datas[user_id], user_data_ys[user_id], userin, kli[user_id], user_id)
        # Оновлюємо повідомлення з новою клавіатурою
        await bot.edit_message_text(
            text=f"{calen_text}",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=keyboard)
    elif callback_query.data == "cur":
        calen_text = f"🌞Сьогодні {weekdays[date.weekday()]}, {date_str}{
            pl}{ct}"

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
        keyboard = calen.create_calendar_keyboard(
            None, None, 0, 0, user_id)
        await bot.edit_message_text(
            text=f"{calen_text}",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=keyboard)
    elif callback_query.data.startswith("stut_"):
        selec = callback_query.data.split("_")[1]

        await bot.send_message(callback_query.from_user.id, f"Обрано день: {selec}")


@router.callback_query(lambda callback_query: callback_query.data.startswith("dayu_") or callback_query.data in ["roz_univ", "nulp", "ed_group", "ignoreu", "sett"])
async def handle_callback(callback_query: types.CallbackQuery, bot: Bot):
    user_id = callback_query.from_user.id
    note_stat[user_id] = False

    # roz_stut[user_id] = callback_query.data
    if callback_query.data == "roz_univ":

        await bot.send_message(callback_query.from_user.id, "Обери університет", reply_markup=inliner.univ)
    elif callback_query.data == "nulp":

        g = rozklad.create_rozk_keyboard(user_id)
        await bot.edit_message_text(
            text="Збережені групи:\n➖➖➖➖➖➖\nНе більше п'яти груп ",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)

    elif callback_query.data == "ed_group":
        # if roz_stut[user_id] == "ed_group":
        # Задаємо статус, що запит на додавання активний
        await bot.send_message(user_id, "Напиши назву групи, наприклад, КБ-208")

        # Очікування відповіді від користувача

        @router.message(lambda message: re.match(r'^[А-ЯІЇЄҐ]{2}-\d{3}$', message.text) or re.match(r'^[А-ЯІЇЄҐ]{2}-\d{2}$', message.text))
        async def check_group_format(message: types.Message):
            user_id = message.from_user.id
            st = calendar.weekday(datetime.now().year,
                                  datetime.now().month, datetime.now().day)
            # Перевірка формату введеної групи
            if re.match(r'^[А-ЯІЇЄҐ]{2}-\d{3}$', message.text) or re.match(r'^[А-ЯІЇЄҐ]{2}-\d{2}$', message.text):
                gr = message.text

                # Якщо у словнику ще немає запису для цього користувача, створюємо його
                if user_id not in spus_gro:
                    spus_gro[user_id] = []

                # Додаємо нову групу, якщо вона ще не була додана
                if len(spus_gro[user_id]) < 5:  # Перевірка на кількість груп
                    if gr not in spus_gro[user_id]:
                        spus_gro[user_id].append(gr)
                        await message.answer(f"Група {gr} збережена.")
                        await rozklad. create_rozk_lpnu(user_id, gr, st, 0)
                        g = await rozklad. create_rozk_b_lpnu(user_id, gr, st)
                        t = roz_stut[user_id]
                        g_message = ''.join(t)
                        await bot.send_message(user_id, text=g_message, reply_markup=g)
                    else:
                        await message.answer(f"Група {gr} вже була збережена.")
                else:
                    await message.answer("Не можна додати більше ніж 5 груп.")
            else:
                await message.answer("Неправильний формат групи. Напишіть у форматі: КБ-208.")
        # roz_stut[user_id] = ""
    elif callback_query.data == "ignoreu":
        await bot.send_message(callback_query.from_user.id, "Ігноровано")
    elif callback_query.data == "sett":

        g = await rozklad. rozk_b_lpnu_sett(user_id)

        await bot.edit_message_text(chat_id=user_id, message_id=callback_query.message.message_id, text="sett", reply_markup=g)

    elif callback_query.data.startswith("dayu_"):
        selec = callback_query.data.split("_")[1]
        print("selec", selec)
        gr = gru[user_id]
        await rozklad. create_rozk_lpnu(user_id, gr, int(selec), 0)
        g = await rozklad. create_rozk_b_lpnu(user_id, gr, int(selec))
        t = roz_stut[user_id]
        g_message = ''.join(t)
        await bot.edit_message_text(chat_id=user_id, message_id=callback_query.message.message_id, text=g_message, reply_markup=g)


@router.callback_query(lambda callback_query: callback_query.data.startswith("dell_") or callback_query.data in ["add_note", "SEV", "CAN", "CHEN", "NOT_ADD", "ADD", "add_plan_day", "add_plan"])
async def handle_callback(callback_query: types.CallbackQuery, bot: Bot):
    user_id = callback_query.from_user.id
    date_str = f"{datetime.now().day}/{datetime.now().month}/{
        datetime.now().year}"
    date = datetime.strptime(date_str, "%d/%m/%Y")
    calen_text = f"🌞Сьогодні {weekdays[date.weekday()]}, {date_str}"
    # note_stat[user_id] = 0
    if callback_query.data == "add_note":
        note_stat[user_id] = 1
        await bot.send_message(user_id, "Записую✍")
    elif callback_query.data == "SEV":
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
        await bot.edit_message_text(chat_id=user_id, message_id=callback_query.message.message_id, text=t, parse_mode="MARKDOWN")
        if len(us_note[user_id]) > 1:
            for key, value in list(us_note[user_id].items())[1:]:
                formatted_notes = "\n".join(
                    [f"\n{key}.  `{value}`"])
                await bot.send_message(chat_id=user_id, text=formatted_notes,  parse_mode="MARKDOWN")
        await bot.send_message(chat_id=user_id, text="Обери дію", reply_markup=replyr.notuv)"""
    elif callback_query.data == "CHEN":
        # await note.create_note(user_id,callback_query,bot)
        print("колбек")
        note_stat[user_id] = 3
        await bot.send_message(user_id, "Записую✍")
        # await note.handle_text(callback_query, bot)
    elif callback_query.data == "CAN":
        print("колбек")
        note_stat[user_id] = 5
        await bot.send_message(user_id, "Не хочеш зберігати?", reply_markup=replyr.yeno)
    elif callback_query.data == "ADD":
        note_stat[user_id] = 8
        await bot.edit_message_text(chat_id=user_id, message_id=callback_query.message.message_id, text=f"На думку `@{note.vlas_nik[user_id]}` ця нотатка може бути для вас корисною:\n\n`{note.send_note_t[user_id]}`\n\nНотатку було додано",  parse_mode="MARKDOWN")
        await note.create_note(user_id, Message, bot)
    elif callback_query.data == "NOT_ADD":
        await bot.edit_message_text(chat_id=user_id, message_id=callback_query.message.message_id, text=f"На думку `@{note.vlas_nik[user_id]}` ця нотатка може бути для вас корисною:\n\n`{note.send_note_t[user_id]}`\n\nВи вирішили не додавати її",  parse_mode="MARKDOWN")
    elif callback_query.data == "add_plan_day":

        # note_stat[user_id] = 0
        # note_stat[user_id] = False
        user_states[user_id] = "start"
        user_counters[user_id] = 0
        ad[user_id] = 0
        kli[user_id] = 0
        user_datas[user_id] = None
        user_data_ys[user_id] = None

        print(f"User ID: {user_id}, State: {user_states[user_id]}")

        zmin_s[user_id] = "calendar"

        keyboard = calen.create_calendar_keyboard(None, None, 0, 0, user_id)
        await bot.send_message(user_id, text=f"{calen_text}", reply_markup=keyboard)
    elif callback_query.data == "add_plan":
        if note_stat[user_id] == 102:
            await bot.send_message(user_id, text="""напиши час, коли все відбудеться, назву події, місце(за бажанням) і опис, якщо потрібно\n Пункти можна міняти місцями, головне дотримуватися деяких правил: \nЧас писати у форматі #гг:хв \nНазву у #" "\nПеред описом поставити знак '#?'\nПеред місцем постав знак '#!'""")
        elif note_stat[user_id] == 103:
            pass
        else:
            note_stat[user_id] = 101
            await bot.send_message(user_id, text="""напиши час, коли все відбудеться, назву події, місце(за бажанням) і опис, якщо потрібно\n Пункти можна міняти місцями, головне дотримуватися деяких правил: \nЧас писати у форматі #гг:хв \nНазву у #" "\nПеред описом поставити знак '#?'\nПеред місцем постав знак '#!'""")
    elif callback_query.data.startswith("dell_"):

        _, nom, tm = callback_query.data.split('_')

        print(f"{nom}___{tm}")
        await note.del_plan(user_id, bot, tm, nom)

        """await rozklad. create_rozk_lpnu(user_id, gr, int(selec), 0)
        g = await rozklad. create_rozk_b_lpnu(user_id, gr, int(selec))
        t = roz_stut[user_id]
        g_message = ''.join(t)
        await bot.edit_message_text(chat_id=user_id, message_id=callback_query.message.message_id, text=g_message, reply_markup=g)"""


@router.callback_query(lambda callback_query: callback_query.data.startswith("cht_") or callback_query.data.startswith("dlt_") or callback_query.data.startswith("send_"))
async def handle_callback(callback_query: types.CallbackQuery, bot: Bot):
    user_id = callback_query.from_user.id

    if callback_query.data.startswith("dlt_"):
        selected = callback_query.data.split("_")[1]
        if user_id not in note.nom:
            note.nom[user_id] = {}

        await bot.send_message(user_id, "Видаляю🗑️")
        note.nom[user_id] = selected
        print(note.nom[user_id])
        await note.del_note(user_id, bot)

    elif callback_query.data.startswith("cht_"):
        selected = callback_query.data.split("_")[1]
        if user_id not in note.nom:
            note.nom[user_id] = {}

        await bot.send_message(user_id, "Редагування✍")
        note_stat[user_id] = 3  # статус для редагування нотатки
        note.nom[user_id] = selected
    elif callback_query.data.startswith("send_"):
        selected = callback_query.data.split("_")[1]
        if user_id not in note.nom:
            note.nom[user_id] = {}

        await bot.send_message(user_id, "Надішли нік користувача, якому хочеш поширити запис\n Користувач повинен користуватися нашим ботом, щоб усе спрацювало)")
        note_stat[user_id] = 7  # статус для редагування нотатки
        note.nom[user_id] = selected


# створення свого розкладу


@router.callback_query(lambda callback_query: callback_query.data in ["roz_ad", "stand", "dm5", "dm1", "dp1", "dp5", "pm5", "pm1", "pp1", "pp5", "next_lev_set", "add_p_roz", "back_p_roz"] or callback_query.data.startswith("s_") or callback_query.data.startswith("dt_") or callback_query.data.startswith("AddPRoz_"))
async def handle_callback(callback_query: types.CallbackQuery, bot: Bot):
    truv_d = 0
    truv_p = 0
    result = 0
    user_id = callback_query.from_user.id
    if callback_query.data == "roz_ad":
        g = await rozklad.own_rozk_sett(user_id)
        await bot.send_message(user_id, "Створення розкладу", reply_markup=g)
    elif callback_query.data == "stand":
        set_ow_r[user_id] = {0: 34, 1: 17, 2: 1, 3: 35, 4: 2, 5: 3, 6: 4, 7: 5, 8: 36, 9: 6,
                             10: 7, 11: 8, 12: 9, 13: 10, 14: 37, 15: 11, 16: 12, 17: 13, 18: 14, 19: 38}
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # -5 до тривалості події
    elif callback_query.data == "dm5":
        if user_id not in truv_diy:
            truv_diy[user_id] = 0
        truv_d = truv_diy[user_id]
        truv_d -= 5
        if truv_d < 0:
            truv_d = 0
        truv_diy[user_id] = truv_d
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # -1 до тривалості події
    elif callback_query.data == "dm1":
        if user_id not in truv_diy:
            truv_diy[user_id] = 0
        truv_d = truv_diy[user_id]
        truv_d -= 1
        if truv_d < 0:
            truv_d = 0
        truv_diy[user_id] = truv_d
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # +1 до тривалості події
    elif callback_query.data == "dp1":
        if user_id not in truv_diy:
            truv_diy[user_id] = 0
        truv_d = truv_diy[user_id]
        truv_d += 1
        truv_diy[user_id] = truv_d
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # +5 до тривалості події
    elif callback_query.data == "dp5":
        if user_id not in truv_diy:
            truv_diy[user_id] = 0
        print(truv_diy[user_id])
        truv_d = truv_diy[user_id]
        truv_d += 5
        truv_diy[user_id] = truv_d
        print(truv_diy[user_id])
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # налаштування перерви в стандартному розкладі
    # -5 до тривалості перерви
    elif callback_query.data == "pm5":
        if user_id not in truv_per:
            truv_per[user_id] = 0
        truv_p = truv_per[user_id]
        truv_p -= 5
        if truv_p < 0:
            truv_p = 0
        truv_per[user_id] = truv_p
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # -1 до тривалості перерви
    elif callback_query.data == "pm1":
        if user_id not in truv_per:
            truv_per[user_id] = 0
        truv_p = truv_per[user_id]
        truv_p -= 1
        if truv_p < 0:
            truv_p = 0
        truv_per[user_id] = truv_p
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # +1 до тривалості перерви
    elif callback_query.data == "pp1":
        if user_id not in truv_per:
            truv_per[user_id] = 0
        truv_p = truv_per[user_id]
        truv_p += 1
        truv_per[user_id] = truv_p
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    # +5 до тривалості перерви
    elif callback_query.data == "pp5":
        if user_id not in truv_per:
            truv_per[user_id] = 0
        truv_p = truv_per[user_id]
        truv_p += 5
        truv_per[user_id] = truv_p
        g = await rozklad.own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Створення розкладу",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)
    elif callback_query.data == "next_lev_set":

        if user_id not in sett_rozkl:
            sett_rozkl[user_id] = {}
        print(user_id)
        result = len(sett_rozkl[user_id])
        print("result", result)
        # if int(result) > 1:
        result += 1

        next_set_ow_r[user_id] = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6}
        user_data = {
            "Тривалість дії": truv_diy.get(user_id, 0),
            "Тривалість переви": truv_per.get(user_id, 0),
            "Час актуальності": will_actual.get(user_id, 0)
        }

        invalid_data = {key: value for key,
                        value in user_data.items() if value <= 0}

        if invalid_data:
            # Створення повідомлення про помилку
            invalid_keys = "\n".join(
                [f"- {key}" for key, value in invalid_data.items()])

            await bot.edit_message_text(
                text=f"Налаштування потребують наступні параметри:\n{
                    invalid_keys}",
                chat_id=callback_query.from_user.id,
                message_id=callback_query.message.message_id)
            """g = await rozklad.own_rozk_sett(user_id)
            await bot.send_message(
                text="Створення розкладу",
                chat_id=callback_query.from_user.id,
                reply_markup=g)"""
            return
        else:
            sett_rozkl[user_id][result] = {
                "diy": truv_diy[user_id], "per": truv_per[user_id], "contin": will_actual[user_id]}
            print(result)
            print(sett_rozkl[user_id][result])
            g = await rozklad.next_lev_own_rozk_sett(user_id)
            await bot.edit_message_text(
                text="Продовження налаштування",
                chat_id=callback_query.from_user.id,
                message_id=callback_query.message.message_id,
                reply_markup=g
            )

            """truv_diy[user_id] = 0
            truv_per[user_id] = 0
            will_actual[user_id] = 0

            set_ow_r[user_id] = {0: 34, 1: 0, 2: 1, 3: 35, 4: 2, 5: 3, 6: 4, 7: 5, 8: 36, 9: 6,
                                 10: 7, 11: 8, 12: 9, 13: 10, 14: 37, 15: 11, 16: 12, 17: 13, 18: 14, 19: 38}"""

    if callback_query.data.startswith("s_"):
        selected = int(callback_query.data.split("_")[1])
        if selected in ["0", "1", "3", "8", "14"]:
            print("pass")
            pass
        elif selected == "2":
            print("personal")
            pass
        elif selected in [4, 5, 6, 7]:
            for i in range(4, 8):
                if i != selected:
                    set_ow_r[user_id][i] = i-2
                else:
                    set_ow_r[user_id][i] = i+15
            g = await rozklad.own_rozk_sett(user_id)
            await bot.edit_message_text(
                text="Створення розкладу",
                chat_id=callback_query.from_user.id,
                message_id=callback_query.message.message_id,
                reply_markup=g)

        elif selected in [9, 10, 11, 12, 13]:
            for i in range(9, 14):
                if i != selected:
                    set_ow_r[user_id][i] = i-3
                else:
                    set_ow_r[user_id][i] = i+14
            g = await rozklad.own_rozk_sett(user_id)
            await bot.edit_message_text(
                text="Створення розкладу",
                chat_id=callback_query.from_user.id,
                message_id=callback_query.message.message_id,
                reply_markup=g)
        elif selected in [15, 16, 17, 18]:
            for i in range(15, 19):
                if i != selected:
                    set_ow_r[user_id][i] = i-4
                else:
                    set_ow_r[user_id][i] = i+13
            g = await rozklad.own_rozk_sett(user_id)
            await bot.edit_message_text(
                text="Створення розкладу",
                chat_id=callback_query.from_user.id,
                message_id=callback_query.message.message_id,
                reply_markup=g)
        elif selected == 19:
            print("remem")
        if user_id not in will_actual:
            will_actual[user_id] = {}
        will_actual[user_id] = selected
    elif callback_query.data.startswith("dt_"):
        selected = int(callback_query.data.split("_")[1])
        for i in range(7):
            if i == selected and next_set_ow_r[user_id][i] < 7:
                panel_roz_d = InlineKeyboardMarkup(
                    inline_keyboard=[
                        [
                            InlineKeyboardButton(text="Додати",
                                                 callback_data=f"AddPRoz_{i}")

                        ],
                        [
                            InlineKeyboardButton(text="Назад",
                                                 callback_data="back_p_roz")

                        ]

                    ]
                )
                # g = await rozklad.next_lev_own_rozk_sett(user_id)
                result = len(sett_rozkl[user_id])
                await bot.edit_message_text(
                    text=f"Розклад № {result}\nНалаштування дня: {
                        rozklad.settin_roz[i]} ",
                    chat_id=callback_query.from_user.id,
                    message_id=callback_query.message.message_id,
                    reply_markup=panel_roz_d)
                # next_set_ow_r[user_id][i] = i+7
            elif i == selected and next_set_ow_r[user_id][i] > 6:
                next_set_ow_r[user_id][i] = i
        print(next_set_ow_r[user_id])
        """g = await rozklad.next_lev_own_rozk_sett(user_id)
        await bot.edit_message_text(
            text="Продовження налаштування",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id,
            reply_markup=g)"""
    elif callback_query.data.startswith("AddPRoz_"):
        selected = int(callback_query.data.split("_")[1])
        """await bot.edit_message_text(
            text=f"Введіть час початку першої дії\nПерерви та графік інших дій \n визначатимуться автоматично",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id, reply_markup=replyr.butttt)"""
        day_of_week_sett_roz[user_id] = selected
        note_stat[user_id] = 501
        await bot.edit_message_text(
            text=f"Введіть час початку першої дії.\n[Перерви та графік інших дій у цей \nдень визначатимуться автоматично] ",
            chat_id=callback_query.from_user.id,
            message_id=callback_query.message.message_id, reply_markup=inliner.butttt)
