from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

# Клавиатура для команды /info
def get_info_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🚀 Начать планирование")],
            [KeyboardButton(text="ℹ️ О боте"), KeyboardButton(text="📞 Поддержка")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

# Клавиатура для отправки геопозиции
def get_location_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📍 Отправить геопозицию", request_location=True)],
            [KeyboardButton(text="🏠 Ввести адрес вручную")],
            [KeyboardButton(text="❌ Отмена")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

# Клавиатура для отмены
def get_cancel_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="❌ Отмена")]],
        resize_keyboard=True,
        one_time_keyboard=True
    )
