from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from keyboards.keyboards import get_info_keyboard, get_location_keyboard, get_cancel_keyboard
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove
from FSMStateGroup.state_group import UserData, user_data_store
from ai import generateRoute

start_router = Router()

# Обработчик команды /start
@start_router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    
    welcome_text = (
        "👋 Добро пожаловать в <b>AI-помощник туриста</b>!\n\n"
        "Я помогу вам создать идеальный маршрут для прогулки по Нижнему Новгороду 🏙️\n\n"
        "Для начала работы нажмите кнопку ниже или используйте команду /info"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=get_info_keyboard(),
        parse_mode="HTML"
    )

# Обработчик команды /info
@start_router.message(Command("info"))
@start_router.message(lambda message: message.text == "ℹ️ О боте")
async def cmd_info(message: Message, state: FSMContext):
    await state.clear()
    
    info_text = (
        "🤖 <b>AI-помощник туриста</b>\n\n"
        "🌟 <b>Возможности бота:</b>\n"
        "• Создание персонализированных маршрутов\n"
        "• Подбор мест по вашим интересам\n"
        "• Оптимальное планирование времени\n"
        "• Учет вашего местоположения\n\n"
        
        "📝 <b>Как это работает:</b>\n"
        "1. Вы указываете ваше местоположение\n"
        "2. Выбираете интересы и предпочтения\n"
        "3. Указываете доступное время\n"
        "4. Получаете готовый маршрут!\n\n"
        
        "📍 <b>Работает в Нижнем Новгороде</b>\n\n"
        "Готовы начать? Нажмите кнопку ниже!"
    )
    
    await message.answer(
        info_text,
        reply_markup=get_info_keyboard(),
        parse_mode="HTML"
    )

# Обработчик кнопки "Начать планирование"
@start_router.message(lambda message: message.text == "🚀 Начать планирование")
async def start_planning(message: Message, state: FSMContext):
    user_id = message.from_user.id
    user_data_store[user_id] = {}
    
    await state.set_state(UserData.waiting_location)
    
    location_text = (
        "📍 <b>Шаг 1 из 3: Ваше местоположение</b>\n\n"
        "Пожалуйста, укажите ваше текущее местоположение:\n\n"
        "• Нажмите кнопку <b>\"📍 Отправить геопозицию\"</b> для автоматического определения\n"
        "• Или <b>\"🏠 Ввести адрес вручную\"</b> если предпочитаете текст\n\n"
        "Это поможет мне построить оптимальный маршрут от вашей точки."
    )
    
    await message.answer(
        location_text,
        reply_markup=get_location_keyboard(),
        parse_mode="HTML"
    )

# Обработчик геопозиции
@start_router.message(UserData.waiting_location, lambda message: message.location is not None)
async def process_location_gps(message: Message, state: FSMContext):
    user_id = message.from_user.id
    location = message.location
    
    user_data_store[user_id]['location'] = {
        'type': 'coordinates',
        'latitude': location.latitude,
        'longitude': location.longitude,
        'display_name': f"Координаты: {location.latitude:.4f}, {location.longitude:.4f}"
    }
    
    await state.set_state(UserData.waiting_interests)
    
    await message.answer(
        "✅ <b>Геопозиция получена!</b>\n\n"
        "🎯 <b>Шаг 2 из 3: Ваши интересы</b>\n\n"
        "Расскажите, что вам интересно? Например:\n"
        "• 🎨 Стрит-арт и граффити\n"
        "• 🏛️ История и архитектура  \n"
        "• ☕ Кофейни и кафе\n"
        "• 🌆 Панорамные виды\n"
        "• 🛍️ Шоппинг и магазины\n"
        "• 🍽️ Рестораны и местная кухня\n"
        "• 🎭 Культура и искусство\n\n"
        "Перечислите через запятую или выберите из примеров выше:",
        reply_markup=get_cancel_keyboard(),
        parse_mode="HTML"
    )

# Обработчик ручного ввода адреса
@start_router.message(UserData.waiting_location, lambda message: message.text == "🏠 Ввести адрес вручную")
async def ask_manual_location(message: Message, state: FSMContext):
    await message.answer(
        "🏠 <b>Введите ваш адрес или местоположение:</b>\n\n"
        "Например:\n"
        "• Улица Большая Покровская, 1\n"
        "• Нижегородский кремль\n"
        "• Площадь Горького\n"
        "• Станция метро Горьковская",
        reply_markup=get_cancel_keyboard(),
        parse_mode="HTML"
    )

# Обработчик текстового местоположения
@start_router.message(UserData.waiting_location)
async def process_location_text(message: Message, state: FSMContext):
    if message.text == "❌ Отмена":
        await cancel_handler(message, state)
        return
        
    user_id = message.from_user.id
    location_text = message.text.strip()
    
    user_data_store[user_id]['location'] = {
        'type': 'text',
        'address': location_text,
        'display_name': location_text
    }
    
    await state.set_state(UserData.waiting_interests)
    
    await message.answer(
        f"✅ <b>Местоположение сохранено:</b> {location_text}\n\n"
        "🎯 <b>Шаг 2 из 3: Ваши интересы</b>\n\n"
        "Расскажите, что вам интересно? Например:\n"
        "• 🎨 Стрит-арт и граффити\n"
        "• 🏛️ История и архитектура  \n"
        "• ☕ Кофейни и кафе\n"
        "• 🌆 Панорамные виды\n"
        "• 🛍️ Шоппинг и магазины\n"
        "• 🍽️ Рестораны и местная кухня\n"
        "• 🎭 Культура и искусство\n\n"
        "Перечислите через запятую:",
        reply_markup=get_cancel_keyboard(),
        parse_mode="HTML"
    )

# Обработчик интересов
@start_router.message(UserData.waiting_interests)
async def process_interests(message: Message, state: FSMContext):
    if message.text == "❌ Отмена":
        await cancel_handler(message, state)
        return
        
    user_id = message.from_user.id
    interests = message.text.strip()
    
    user_data_store[user_id]['interests'] = interests
    
    await state.set_state(UserData.waiting_time)
    
    await message.answer(
        f"✅ <b>Интересы сохранены:</b> {interests}\n\n"
        "⏱️ <b>Шаг 3 из 3: Свободное время</b>\n\n"
        "Сколько времени у вас есть на прогулку?\n\n"
        "Например:\n"
        "• 2 часа\n"
        "• 3.5 часа\n"
        "• 1 час 30 минут\n"
        "• 4 часа\n\n"
        "Укажите в любом удобном формате:",
        reply_markup=get_cancel_keyboard(),
        parse_mode="HTML"
    )

# Обработчик времени
@start_router.message(UserData.waiting_time)
async def process_time(message: Message, state: FSMContext):
    if message.text == "❌ Отмена":
        await cancel_handler(message, state)
        return
        
    user_id = message.from_user.id
    time_available = message.text.strip()
    
    user_data_store[user_id]['time'] = time_available
    
    await process_complete_data(user_id, message, state)

# Функция обработки собранных данных
async def process_complete_data(user_id: int, message: Message, state: FSMContext):
    """Обработка всех собранных данных и генерация ответа"""
    
    user_data = user_data_store.get(user_id, {})
    
    if not all(key in user_data for key in ['location', 'interests', 'time']):
        await message.answer(
            "❌ Не все данные были собраны. Давайте начнем заново.",
            reply_markup=get_info_keyboard()
        )
        await state.clear()
        return
    
    location = user_data['location']['display_name']
    interests = user_data['interests']
    time_available = user_data['time']
    
    summary_text = (
        "🎉 <b>Все данные получены!</b>\n\n"
        "✅ <b>Собранная информация:</b>\n"
        f"📍 <b>Местоположение:</b> {location}\n"
        f"🎯 <b>Интересы:</b> {interests}\n"
        f"⏱️ <b>Время:</b> {time_available}\n\n"
        "🔄 <b>Генерирую ваш персональный маршрут...</b>\n\n"
        "<i>Это займет несколько секунд</i>"
    )
    
    await message.answer(
        summary_text,
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="HTML"
    )
    
    
    route_result = await generate_route(user_data)
    await message.answer(
        route_result,
        reply_markup=get_info_keyboard(),
        parse_mode="HTML"
    )
    
    # Очищаем состояние и данные
    await state.clear()
    if user_id in user_data_store:
        del user_data_store[user_id]

# Обработчик отмены
@start_router.message(lambda message: message.text == "❌ Отмена")
async def cancel_handler(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None:
        return
    
    user_id = message.from_user.id
    if user_id in user_data_store:
        del user_data_store[user_id]
    
    await state.clear()
    
    await message.answer(
        "❌ Действие отменено.\n\n"
        "Вы можете начать заново с помощью /start",
        reply_markup=get_info_keyboard()
    )

# Обработчик поддержки
@start_router.message(lambda message: message.text == "📞 Поддержка")
async def support_handler(message: Message):
    support_text = (
        "📞 <b>Поддержка</b>\n\n"
        "Если у вас возникли вопросы или проблемы:\n\n"
        "• Напишите нам: @entity303\n"
        "• Используйте команду /start для перезапуска бота\n\n"
        "Мы всегда готовы помочь! 💫"
    )
    
    await message.answer(support_text, parse_mode="HTML")

# Функция генерации маршрута
async def generate_route(user_data: dict) -> str:
    """Функция для генерации маршрута на основе данных пользователя"""
    return generateRoute(user_data['interests'], user_data['time'], user_data['location'])
