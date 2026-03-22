from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from bot.keyboards.services_kb import services_keyboard

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "👋 Добро пожаловать!\n\nВыберите услугу:",
        reply_markup=services_keyboard
    )
    