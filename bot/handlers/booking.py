from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, Contact
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove

from bot.states.booking_state import BookingState
from bot.keyboards.dates_kb import get_dates_keyboard
from bot.keyboards.time_kb import get_time_keyboard
from bot.keyboards.phone_kb import phone_keyboard
from bot.config import ADMIN_ID

router = Router()

# Словарь для красивых названий услуг
service_names = {
    "haircut": "💇 Стрижка",
    "manicure": "💅 Маникюр",
    "massage": "💆 Массаж"
}

# 1️⃣ Выбор услуги
@router.callback_query(F.data.startswith("service"))
async def choose_service(callback: CallbackQuery, state: FSMContext):
    service = callback.data.split("_")[1]
    await state.update_data(service=service)
    await state.set_state(BookingState.date)
    await callback.message.answer(
        "📅 Выберите дату:",
        reply_markup=get_dates_keyboard()
    )
    await callback.answer()

# 2️⃣ Выбор даты
@router.callback_query(F.data.startswith("date"))
async def choose_date(callback: CallbackQuery, state: FSMContext):
    date = callback.data.split("_")[1]
    await state.update_data(date=date)
    await state.set_state(BookingState.time)
    await callback.message.answer(
        "⏰ Выберите время:",
        reply_markup=get_time_keyboard()
    )
    await callback.answer()

# 3️⃣ Выбор времени
@router.callback_query(F.data.startswith("time"))
async def choose_time(callback: CallbackQuery, state: FSMContext):
    time = callback.data.split("_")[1]
    await state.update_data(time=time)
    await state.set_state(BookingState.name)
    await callback.message.answer(
        "Введите ваше имя:"
    )
    await callback.answer()

# 4️⃣ Ввод имени
@router.message(BookingState.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(BookingState.phone)
    await message.answer(
        "📞 Введите ваш телефон или нажмите кнопку ниже:",
        reply_markup=phone_keyboard
    )

# 5️⃣ Получение телефона (текст или контакт)
@router.message(BookingState.phone, F.contact)
async def get_phone_contact(message: Message, state: FSMContext):
    phone = message.contact.phone_number
    await process_booking(state, message, phone)

@router.message(BookingState.phone)
async def get_phone_text(message: Message, state: FSMContext):
    phone = message.text
    await process_booking(state, message, phone)

# Общая функция обработки
async def process_booking(state: FSMContext, message: Message, phone: str):
    await state.update_data(phone=phone)
    data = await state.get_data()

    text_preview = (
        "Проверьте ваши данные:\n\n"
        f"Услуга: {service_names.get(data['service'], data['service'])}\n"
        f"Дата: {data['date']}\n"
        f"Время: {data['time']}\n"
        f"Имя: {data['name']}\n"
        f"Телефон: {data['phone']}\n\n"
        "✅ Подтвердите запись"
    )

    await state.set_state(BookingState.phone)  # остаёмся в состоянии до подтверждения
    await message.answer(text_preview, reply_markup=ReplyKeyboardRemove())
    # Для простоты сразу отправляем админу (можно добавить отдельную кнопку "Подтвердить")
    admin_text = (
        "📅 Новая запись\n\n"
        f"Услуга: {service_names.get(data['service'], data['service'])}\n"
        f"Дата: {data['date']}\n"
        f"Время: {data['time']}\n"
        f"Имя: {data['name']}\n"
        f"Телефон: {data['phone']}"
    )
    await message.bot.send_message(ADMIN_ID, admin_text)
    await message.answer("✅ Ваша запись отправлена!")
    await state.clear()
    

