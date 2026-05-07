from datetime import datetime, timedelta
from aiogram import Router, types, Bot
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
import asyncio
from keyboards import replyr, inliner
from data.state import stat_stat, us_plan, note_stat, seld
datanel = f"{datetime.now().day}/{datetime.now().month}/{
    datetime.now().year}"


async def check_periodically(bot: Bot):
    while True:
        now = datetime.now()
        current_date = now.strftime("%d-%m-%Y")  # Формат дати
        current_time = now.strftime("%H:%M")     # Формат часу

        # Перевіряємо кожного користувача в user_events
        for user_id, events_by_date in list(us_plan.items()):
            # Перевіряємо, чи є сьогоднішня дата серед ключів
            if current_date in events_by_date:
                # Перевіряємо кожен час у словнику для сьогоднішньої дати
                for event_time, event_description in events_by_date[current_date].items():
                    if event_time == current_time:
                        await bot.send_message(user_id, f"Нагадування: {event_description}")
                        # Видаляємо подію після відправки повідомлення, якщо це потрібно
                        # del us_plan[user_id][current_date][event_time]
                        # Видаляємо дату, якщо всі події на цей день були відправлені
                        '''if not us_plan[user_id][current_date]:
                            del us_plan[user_id][current_date]'''

        # Затримка на 60 секунд перед наступною перевіркою
        await asyncio.sleep(60)


async def send_plans_for_today(user_id: int, bot: Bot):
    """Функція для відправлення планів на сьогодні для користувача."""
    if note_stat[user_id] == 102 or note_stat[user_id] == 103:
        date_str = f"{seld[user_id]}/{datetime.now().month}/{
            datetime.now().year}"
        print("1")
        t = "Жодних планів на цей день, хочеш додати?"
    else:
        date_str = datanel
        t = "Жодних планів на сьогодні, хочеш додати?"

    print(date_str)

    if user_id not in us_plan or date_str not in us_plan[user_id]:
        await bot.send_message(user_id, text=t, reply_markup=inliner.not_plan)
    elif not us_plan[user_id][date_str]:
        await bot.send_message(user_id, text=t, reply_markup=inliner.not_plan)
    else:
        for i, (time, details) in enumerate(us_plan[user_id][date_str].items(), start=1):
            but = InlineKeyboardMarkup(
                inline_keyboard=[
                    [
                        InlineKeyboardButton(
                            text="Видалити🗑", callback_data=f"dell_{i}_{time}"
                        )
                    ]
                ]
            )
            await bot.send_message(user_id, f"{i} \n{details}", reply_markup=but)

        # await bot.send_message(user_id, "Обери дію", reply_markup=replyr.knop)
