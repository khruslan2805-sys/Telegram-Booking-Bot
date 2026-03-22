from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_time_keyboard():

    times = ["10:00", "12:00", "14:00", "16:00", "18:00"]

    keyboard = []

    for time in times:
        keyboard.append(
            [InlineKeyboardButton(text=time, callback_data=f"time_{time}")]
        )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
