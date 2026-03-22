from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime, timedelta


def get_dates_keyboard():

    keyboard = []

    for i in range(3):
        day = datetime.now() + timedelta(days=i)
        date_str = day.strftime("%d-%m")

        keyboard.append(
            [InlineKeyboardButton(text=date_str, callback_data=f"date_{date_str}")]
        )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)
