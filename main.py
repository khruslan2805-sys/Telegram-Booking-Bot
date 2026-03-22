import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from bot.config import BOT_TOKEN
from bot.handlers import start, booking


async def main():
    # создаём хранилище состояний
    storage = MemoryStorage()
    
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=storage)

    # подключаем роутеры
    dp.include_router(start.router)
    dp.include_router(booking.router)

    print("🚀 Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
    