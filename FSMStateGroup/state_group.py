from aiogram.fsm.state import State, StatesGroup

# Состояния FSM
class UserData(StatesGroup):
    waiting_location = State()
    waiting_interests = State()
    waiting_time = State()

# Данные пользователей (временное хранилище)
user_data_store = {}