from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
# from data.state import but_sav


menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='ℹ'),
            KeyboardButton(text='🤪'),
            KeyboardButton(text='🌏'),
            KeyboardButton(text='🤪'),
            KeyboardButton(text='💬')
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True
)
notuv = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Додати➕")

        ],
        [
            KeyboardButton(text="Головне меню☰")
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True
)
yeno = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Зберегти"),
            KeyboardButton(text="Не зберегати")

        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True
)


main = ReplyKeyboardMarkup(
    keyboard=[
        [

            KeyboardButton(text="🔔"),
            KeyboardButton(text="☰")

        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True
)
# KeyboardButton(text="⚙"),KeyboardButton(text="🌐"),

pl_d = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Додати')
        ],
        [
            KeyboardButton(text='Події сьогодні')
        ],
        [
            KeyboardButton(text='Календар')
        ],
        [
            KeyboardButton(text='Головне меню☰')
        ]],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True
)
pl_t = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Додати')
        ],
        [
            KeyboardButton(text='Події на цей день')
        ],
        [
            KeyboardButton(text='Календар')
        ],
        [
            KeyboardButton(text='Головне меню☰')
        ]],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True
)
knop = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Додати')],
        [KeyboardButton(text='Календар')],
        [KeyboardButton(text='Головне меню☰')],
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True,
)
butttt = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Скасувати")

        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder='Оберіть дію',
    selective=True
)
