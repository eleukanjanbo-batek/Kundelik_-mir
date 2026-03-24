from aiogram import Router, types

router = Router()

@router.message(lambda message: message.text == "💧 Suv ichdim")
async def water_handler(message: types.Message):
    await message.answer("💧 Suv loglandi! (jamoa keyin DB bilan ishlaydi)")