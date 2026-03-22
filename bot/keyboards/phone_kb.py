from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

phone_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📞 Отправить мой номер", request_contact=True)]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)
