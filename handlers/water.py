from aiogram import Router, types

router = Router()

@router.message(lambda message: message.text == "📊 Bugungi holat")
async def stats_handler(message: types.Message):
    await message.answer("📊 Bugungi statistikani ko‘rish (jamoa keyin DB bilan ishlaydi)")