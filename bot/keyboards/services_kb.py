from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


services_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="💇 Стрижка", callback_data="service_haircut")],
        [InlineKeyboardButton(text="💅 Маникюр", callback_data="service_manicure")],
        [InlineKeyboardButton(text="💆 Массаж", callback_data="service_massage")],
    ]
)
