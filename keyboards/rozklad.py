from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram import Bot, types
import aiohttp
from datetime import datetime, timedelta
import calendar
import requests
from bs4 import BeautifulSoup

import re

from data.state import roz_stut, spus_gro, gru, kesh_day_roz_gr, kesh_day_roz_st, day_schedule, set_ow_r, truv_diy, truv_per, next_set_ow_r, sett_rozkl

short_days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт']

chas = ["0", "8:30-9:50", "10:05-11:25", "11:40-13:00", "13:15-14:35",
        "14:50-16:10", "16:25-17:45", "18:00-19:20", "19:30-20:50"]
para = ["0", "1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣"]


def create_rozk_keyboard(user_id: int) -> InlineKeyboardMarkup:
    # spus_gro[user_id] = []
    # g = spus_gro[user_id]
    keyboard_builder = InlineKeyboardBuilder()
    if user_id not in spus_gro:
        print("пустий список")
        keyboard_builder.add(InlineKeyboardButton(
            text="Додати групу", callback_data="ed_group"))

    else:

        grop = spus_gro[user_id]
        for g in grop:
            keyboard_builder.add(InlineKeyboardButton(
                text=str(g), callback_data=f"nulp_{str(g)}"))
        if len(grop) >= 5:
            pass
        else:
            keyboard_builder.add(InlineKeyboardButton(
                text="Додати групу", callback_data="ed_group"))
    keyboard_builder.adjust(1)
    return keyboard_builder.as_markup()


async def create_rozk_lpnu(user_id: int, gr: str, st: int, tyj) -> InlineKeyboardMarkup:
    """st = calendar.weekday(datetime.now().year,
                          datetime.now().month, datetime.now().day)"""
    print(user_id)
    print(f"grupa {gr}")
    if st == 5 or st == 6:
        st = 0
    print("st ", st)

    if f"{gr}_{st}" not in kesh_day_roz_gr:
        kesh_day_roz_gr[f"{gr}_{st}"] = {}
        print("hello1")

    if user_id not in kesh_day_roz_st:
        kesh_day_roz_st[user_id] = {}
        print("hello2")

    # if f"{gr}_{st}" in kesh_day_roz_gr:
    if kesh_day_roz_gr[f"{gr}_{st}"]:
        print("hello")
        roz_stut[user_id] = kesh_day_roz_gr[f"{gr}_{st}"]

    elif user_id in kesh_day_roz_st and f"{gr}_{st}" in kesh_day_roz_st[user_id]:
        if kesh_day_roz_st[user_id][f"{gr}_{st}"]:
            print("1")
            # roz = kesh_day_roz_gr[user_id][f"{st}_{tyj}"]
            roz_stut[user_id] = kesh_day_roz_st[user_id][f"{gr}_{st}"]

    else:
        print("2")
        # day_schedule = f"\nРозклад\n"
        day_schedule = ""
        print(day_schedule)

        temp_schedule = {}
        pair_counter = {}
        for i in [1, 3]:
            url = f"https://student.lpnu.ua/students_schedule?studygroup_abbrname={
                gr}&semestr=1&semestrduration={i}"
            response = requests.get(url)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "html.parser")

                # Отримуємо всі дні тижня
                day_headers = soup.find_all(
                    "span", class_="view-grouping-header")

                # schedule_list = []
                target_day = short_days[st]
                print("lkjsv", target_day)

                # Проходимо по кожному дню тижня
                for day_header in day_headers:
                    day = day_header.get_text().strip()  # День тижня
                    # print(f"\nДень тижня: {day}")
                    if day == target_day:
                        # week = "Знаменник" if tyj == 0 else "Чисельник"
                        # day_schedule = f"\nТиждень на сайті: {week
                        #                                      }\n"
                        # Шукаємо першу пару після дня
                        next_element = day_header.find_next_sibling()

                        # Проходимо по всіх парах до наступного дня або до кінця розкладу
                        kl = True
                        while next_element:
                            if next_element.name == 'h3':
                                pair_number = next_element.get_text()
                                # Шукаємо відповідний розклад для цієї пари
                                schedule_div = next_element.find_next(
                                    'div', class_='stud_schedule')
                                if schedule_div:
                                    rows = schedule_div.find_all(
                                        'div', class_='views-row')
                                    for row in rows:
                                        print("row  ", pair_number)
                                        if pair_number not in pair_counter:
                                            pair_counter[pair_number] = 0

                                            # Збільшуємо лічильник

                                        pair_counter[pair_number] += 1

                                        # Створюємо унікальний ключ
                                        unique_key = f"{pair_number}_{
                                            pair_counter[pair_number]}"
                                        print("uniq  ", unique_key)

                                        week_color_div = row.find(
                                            'div', class_='week_color')
                                        row_id = week_color_div.get(
                                            'id') if week_color_div else None
                                        if row_id:
                                            if row_id.endswith('_full'):
                                                week_type = "full"
                                            elif row_id.endswith('_chys'):
                                                week_type = "chys"
                                            elif row_id.endswith('_znam'):
                                                week_type = "znam"
                                            else:
                                                week_type = "інше"
                                            print("тиждень  ", week_type)
                                        if tyj == 0:
                                            if week_color_div:

                                                # Додаємо лише пари для поточного тижня
                                                # week_type = "Чисельник" if row_id in [
                                                #    'group_chys', 'sub_1_chys', 'sub_2_chys', 'sub_3_chys', 'sub_4_chys'] else "Обидва тижні"

                                                # Виводимо інформацію про розклад
                                                content = row.get_text(
                                                    separator='\n').strip()
                                                group_content = row.find(
                                                    'div', class_='group_content')
                                                if group_content:
                                                    # Видаляємо span з URL
                                                    schedule_links = group_content.find_all(
                                                        'span', class_='schedule_url_link')
                                                    dus = ""
                                                    for span in schedule_links:
                                                        span.decompose()
                                                        dus = "💻"

                                                # Отримуємо текст без URL
                                                    content_with_group = group_content.get_text(
                                                        separator='\n').strip()
                                                    # if not kl:
                                                    # day_schedule += f"\n➖➖➖➖➖{para[int(pair_number)]}➖➖➖➖➖"
                                                    lin = content_with_group.splitlines()
                                                    s_p = lin[1].strip()
                                                    s_p_b_c, s_p_a_c = s_p.split(
                                                        ',', 1)
                                                    s_p_m_c, s_p_aa_c = s_p_a_c.rsplit(
                                                        ',', 1)
                                                    day_schedule += f"\n{para[int(pair_number)]} {dus} {
                                                        lin[0].strip()},{s_p_aa_c}\n🎓 {s_p_b_c}\n📍{s_p_m_c}\n🕗 {chas[int(pair_number)]}"
                                                    print(day_schedule)
                                                    temp_schedule[unique_key] = day_schedule
                                                    day_schedule = ""
                                                    print("yes1")
                                                    # print(
                                                    #    f"    {week_type}: {content}")
                                                    # kl = False
                                        else:
                                            if not week_color_div or row_id in ['group_full', 'sub_1_full', 'sub_2_full', 'sub_3_full', 'sub_4_full']:

                                                # week_type = "Знаменник" if row_id in [
                                                #    'group_znam', 'sub_1_znam', 'sub_2_znam', 'sub_3_znaml', 'sub_4_znaml'] else "Обидва тижні"

                                                content = row.get_text(
                                                    separator='\n').strip()
                                                group_content = row.find(
                                                    'div', class_='group_content')
                                                if group_content:
                                                    # Видаляємо span з URL
                                                    schedule_links = group_content.find_all(
                                                        'span', class_='schedule_url_link')
                                                    dus = ""
                                                    for span in schedule_links:
                                                        span.decompose()
                                                        dus = "💻"

                                                # Отримуємо текст без URL
                                                    content_with_group = group_content.get_text(
                                                        separator='\n').strip()
                                                    # if not kl:
                                                    # day_schedule += f"\n➖➖➖➖➖{
                                                    #    para[int(pair_number)]}➖➖➖➖➖"
                                                    lin = content_with_group.splitlines()
                                                    s_p = lin[1].strip()
                                                    s_p_b_c, s_p_a_c = s_p.split(
                                                        ',', 1)
                                                    s_p_m_c, s_p_aa_c = s_p_a_c.rsplit(
                                                        ',', 1)
                                                    day_schedule = f"\n{para[int(pair_number)]} {dus} {
                                                        lin[0].strip()},{s_p_aa_c}\n🎓 {s_p_b_c}\n📍{s_p_m_c}\n🕗 {chas[int(pair_number)]}"
                                                    print(day_schedule)
                                                    temp_schedule[unique_key] = day_schedule
                                                    day_schedule = ""
                                                    print("yes2")

                                                    # print(
                                                    #    f"    {week_type}: {content}")
                                                    # kl = False
                            """kesh_day_roz_gr[f"{gr}_{
                                st}"] = day_schedule.strip()"""

                            next_element = next_element.find_next_sibling()

                            # Якщо наступний елемент є іншим днем тижня, виходимо з циклу
                            if next_element and next_element.name == 'span' and 'view-grouping-header' in next_element.get('class', []):
                                break
        for key in sorted(temp_schedule.keys(), key=lambda x: int(x.split('_')[0])):
            # for inner_key in temp_schedule[key]:
            day_schedule += temp_schedule[key] + "\n➖➖➖➖➖➖➖➖➖➖"
        day_schedule = day_schedule[:-len("➖➖➖➖➖➖➖➖➖➖")]
        tut = f"\nРозклад групи {gr}\n\n"
        roz_stut[user_id] = tut + day_schedule.strip()
        kesh_day_roz_gr[f"{gr}_{st}"] = tut + day_schedule.strip()
        kesh_day_roz_st[user_id].update({
            f"{st}_{tyj}": tut + day_schedule.strip()
        })


async def create_rozk_b_lpnu(user_id: int, gr: str, st) -> InlineKeyboardMarkup:
    gru[user_id] = gr

    if st == 5 or st == 6:
        st = 0
    keyboard_builder = InlineKeyboardBuilder()
    if st == 0:
        keyboard_builder.add(InlineKeyboardButton(
            text=f"⚪{short_days[st]}", callback_data="ignoreu"))
        for i in range(1, 5):
            keyboard_builder.add(InlineKeyboardButton(
                text=f"⚫{short_days[i]}", callback_data=f"dayu_{i}"))
    else:
        for i in range(0, st):
            keyboard_builder.add(InlineKeyboardButton(
                text=f"⚫{short_days[i]}", callback_data=f"dayu_{i}"))
        keyboard_builder.add(InlineKeyboardButton(
            text=f"⚪{short_days[st]}", callback_data="ignoreu"))
        for i in range(st+1, 5):
            keyboard_builder.add(InlineKeyboardButton(
                text=f"⚫{short_days[i]}", callback_data=f"dayu_{i}"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"⚙Налаштування", callback_data="sett"))

    keyboard_builder.adjust(5, 1)
    return keyboard_builder.as_markup()


async def rozk_b_lpnu_sett(user_id: int) -> InlineKeyboardMarkup:

    keyboard_builder = InlineKeyboardBuilder()

    keyboard_builder.add(InlineKeyboardButton(
        text=f"І група", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"Обидві", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"ІІ група", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"Чисельник", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"Знаменник", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"Автозаміна тижня", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"Видалити зі збережених", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"Нагадувати", callback_data="s"))
    keyboard_builder.add(InlineKeyboardButton(
        text=f"Розклад", callback_data="s"))

    keyboard_builder.adjust(3, 2, 1, 1, 1, 1)
    return keyboard_builder.as_markup()

sett_r = ['⚫Навч-й', '⚫Персон-й', '⚫45', '⚫60', '⚫120', '⚫Інш.', '⚫5', '⚫10', '⚫15', '⚫20', '⚫Зміш.', '⚫День', '⚫Тиж.', '⚫Міс.', '⚫Рік', '⚫Увімк', '⚫Вимк',
          '⚪Навч-й', '⚪Персон-й', '⚪45', '⚪60', '⚪120', '⚪Інш.', '⚪5', '⚪10', '⚪15', '⚪20', '⚪Зміш.', '⚪День', '⚪Тиж.', '⚪Міс.', '⚪Рік', '⚪Увімк', '⚪Вимк', 'Вид:', '🔽Тривалість дії(хв)🔽', '🔽Тривалість перерви(хв)🔽', '🔽Буде актуальний🔽', 'Нагадувати', 'Нагадувати✅']


async def own_rozk_sett(user_id: int) -> InlineKeyboardMarkup:

    keyboard_builder = InlineKeyboardBuilder()

    # t = len(sett_r)
    if user_id not in set_ow_r or (set_ow_r[user_id][1] == 0 and set_ow_r[user_id][2] == 1):
        # set_ow_r[user_id] = {1: 1}
        # print(set_ow_r[user_id][1])
        keyboard_builder.add(InlineKeyboardButton(
            text=f"{sett_r[34]}", callback_data="s"))
        keyboard_builder.add(InlineKeyboardButton(
            text=f"{sett_r[0]}", callback_data="stand"))
        keyboard_builder.add(InlineKeyboardButton(
            text=f"{sett_r[1]}", callback_data="s"))
        keyboard_builder.adjust(3)
    elif set_ow_r[user_id][1] == 17:
        for i in range(3):
            keyboard_builder.add(InlineKeyboardButton(
                text=f"{sett_r[int(set_ow_r[user_id][i])]}", callback_data=f"s_{i}"))
        keyboard_builder.add(InlineKeyboardButton(
            text="🔽Тривалість дії(хв)🔽", callback_data="s"))
        keyboard_builder.add(InlineKeyboardButton(
            text="-5", callback_data="dm5"))
        keyboard_builder.add(InlineKeyboardButton(
            text="-1", callback_data="dm1"))
        if user_id not in truv_diy or truv_diy[user_id] == 0:
            keyboard_builder.add(InlineKeyboardButton(
                text="__", callback_data="tr_d"))
        else:
            keyboard_builder.add(InlineKeyboardButton(
                text=f"{truv_diy[user_id]}", callback_data="s"))
        keyboard_builder.add(InlineKeyboardButton(
            text="+1", callback_data="dp1"))
        keyboard_builder.add(InlineKeyboardButton(
            text="+5", callback_data="dp5"))
        keyboard_builder.add(InlineKeyboardButton(
            text="🔽Тривалість перерви(хв)🔽", callback_data="s"))
        keyboard_builder.add(InlineKeyboardButton(
            text="-5", callback_data="pm5"))
        keyboard_builder.add(InlineKeyboardButton(
            text="-1", callback_data="pm1"))
        if user_id not in truv_per or truv_per[user_id] == 0:
            keyboard_builder.add(InlineKeyboardButton(
                text="__", callback_data="tr_d"))
        else:
            keyboard_builder.add(InlineKeyboardButton(
                text=f"{truv_per[user_id]}", callback_data="s"))
        keyboard_builder.add(InlineKeyboardButton(
            text="+1", callback_data="pp1"))
        keyboard_builder.add(InlineKeyboardButton(
            text="+5", callback_data="pp5"))
        keyboard_builder.add(InlineKeyboardButton(
            text="🔽Буде актуальний🔽", callback_data="s"))

        for i in range(15, 19):
            keyboard_builder.add(InlineKeyboardButton(
                text=f"{sett_r[int(set_ow_r[user_id][i])]}", callback_data=f"s_{i}"))
        keyboard_builder.add(InlineKeyboardButton(
            text="Заповнити розклад", callback_data="next_lev_set"))
        # keyboard_builder.adjust(3, 1, 4, 1, 5, 1, 4, 1, 1)
        keyboard_builder.adjust(3, 1, 5, 1, 5, 1, 4, 1)

    return keyboard_builder.as_markup()

settin_roz = ["Понеділок", "Вівторок", "Середа", "Четвер", "П'ятниця", "Субота", "Неділя",
              "Понеділок📋", "Вівторок📋", "Середа📋", "Четвер📋", "П'ятниця📋", "Субота📋", "Неділя📋"]


async def next_lev_own_rozk_sett(user_id: int) -> InlineKeyboardMarkup:
    print(next_set_ow_r[user_id])
    keyboard_builder = InlineKeyboardBuilder()
    for i in range(7):
        keyboard_builder.add(InlineKeyboardButton(
            text=f"{settin_roz[int(next_set_ow_r[user_id][i])]}", callback_data=f"dt_{i}"))

    keyboard_builder.adjust(1, 1, 1, 1, 1, 1, 1)
    return keyboard_builder.as_markup()


async def next_rozk_sett(user_id: int, message: types.Message, bot: Bot) -> InlineKeyboardMarkup:
    start_rozk = message.text
    pattern = r"(\d+)[^\d]+(\d+)"
    match = re.match(pattern, start_rozk.strip())

    if match:
        hours, minutes = int(match.group(1)), int(match.group(2))

        # Перевірка валідності годин і хвилин
        if 0 <= hours <= 23 and 0 <= minutes <= 59:
            diy_value = truv_diy[user_id]
            print(f"{hours}--{minutes}")
            user_time = f"{hours}:{minutes}"
            user_time_obj = datetime.strptime(user_time, "%H:%M")
            print(user_time_obj)
            updated_time = user_time_obj + timedelta(minutes=diy_value)
            print(updated_time)
            if updated_time.hour < int(hours):
                print("Час перевищує 24 години.")
            else:

                return hours, minutes
        else:
            print(
                "Невалідний час: години повинні бути між 0-23, хвилини між 0-59.")
    else:
        print(
            "Неправильний формат. Введіть час у форматі ГГ:ХХ, використовуючи будь-який розділювач.")


async def podiy_rozkl(message: types.Message, bot: Bot):
    user_id = message.from_user.id
    text = message.text
    results = {}
    kno = None
    res = {}
    result = len(sett_rozkl[user_id])
    # Зберігаємо текст до ключа
    # print(note_stat[user_id])
    # Регулярний вираз для формату часу
    # time_pattern = r'(\d{2}:\d{2})'  # Формат часу
    ke = 0
    # Обробляємо текст по символах #
    for char in text.split('#'):
        if char.strip():  # Якщо частина не порожня
            ke += 1
            char = char.strip()
            # Перший символ після # визначає тип
            if char.startswith('"'):  # Текст у лапках
                key = 'Назва'
                value = char.strip()  # Зберігаємо текст у лапках
                results[key] = value
                res[ke] = key
            elif char.startswith('!'):
                key = 'Місце'
                value = char[1:].strip()  # Зберігаємо текст після !
                results[key] = value
                res[ke] = key

            elif char.startswith('?'):
                key = 'Опис'
                value = char[1:].strip()  # Зберігаємо текст після ?
                results[key] = value
                res[ke] = key

    # Формуємо відповідь
    if results:
        missing_keys = []

        if 'Назва' not in results:
            response = f"Відсутній обов'язковий ключ: {
                ', '.join(missing_keys)}"
        else:
            # Формуємо відповідь у необхідному порядку, якщо всі обов'язкові ключі є
            order = ['Назва', 'Місце', 'Опис']
            response = f"Час: {sett_rozkl[user_id][result]['hor']}:{
                sett_rozkl[user_id][result]['min']}\n"
            response += "\n".join(
                f"{key}: {results[key]}" for key in order if key in results)
        print(missing_keys)
    else:
        response = "Нічого не знайдено."
    await bot.send_message(user_id, text=f"{response}")

    """new_event_details = {
        'Назва': results.get('Назва', ''),
        'Місце': results.get('Місце', ''),
        'Опис': results.get('Опис', '')
    }"""

    """  if note_stat[user_id] == 101:
        # Переконуємося, що user_id існує в us_plan
        date_str = datanel
        if user_id not in us_plan:
            us_plan[user_id] = {}

        # Переконуємося, що date_str існує в us_plan[user_id]
        if date_str not in us_plan[user_id]:
            us_plan[user_id][date_str] = {}

        print("respons    ", us_plan[user_id][date_str])
        kno = replyr.pl_d

        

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

"""
