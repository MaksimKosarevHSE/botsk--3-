from aiogram.fsm.storage.memory import MemoryStorage
from aiogram import Bot, Dispatcher
from handler.start import start_router
from dotenv import load_dotenv
import asyncio
import logging
import os

load_dotenv()

# Логирование
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Инициализация бота и диспетчера
bot = Bot(token=os.environ["TOKEN_BOT"])
dp = Dispatcher(storage=MemoryStorage())

# Инициализация роутера
dp.include_router(start_router)

# Запуск бота
async def main():
    logger.info("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())