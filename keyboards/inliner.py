from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


rozk = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Універи", callback_data="roz_univ")
        ],
        [
            InlineKeyboardButton(text="Створити власний",
                                 callback_data="roz_ad")
        ],
        [
            InlineKeyboardButton(text="Збережені", callback_data="roz_saved")
        ]
    ]
)

univ = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="НУЛП",
                                 callback_data="nulp")

        ]
    ]
)

not_inl = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Створити",
                                 callback_data="add_note")

        ]
    ]
)
not_plan = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Додати",
                                 callback_data="add_plan")

        ],
        [
            InlineKeyboardButton(text="Переглянути інші дні",
                                 callback_data="add_plan_day")

        ]

    ]
)
craft = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="❌", callback_data="CAN"),
            InlineKeyboardButton(text="✍", callback_data="CHEN"),
            InlineKeyboardButton(text="✅", callback_data="SEV")

        ]
    ]
)
dod = InlineKeyboardMarkup(
    inline_keyboard=[
        [

            InlineKeyboardButton(text="Додати➕", callback_data="ADD"),
            InlineKeyboardButton(text="Не додавати❌", callback_data="NOT_ADD")

        ]
    ]
)
butttt = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Кнопка",
                                 callback_data="s")

        ]

    ]
)
