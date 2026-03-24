import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
import os

from handlers import start, water, stats
from utils.db import create_tables

# .env faylini yuklaymiz
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # DB yaratish
    create_tables()

    # Router ulash
    dp.include_router(start.router)
    dp.include_router(water.router)
    dp.include_router(stats.router)

    print("Bot ishga tushdi 🚀")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())