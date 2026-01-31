from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.filters import CommandStart
from config import Settings
from db_control import *

main_router = Router()

@main_router.message(CommandStart())
async def start_handler(message:Message):
    add_user(message.from_user.id)
    await message.answer(
        text= "Напишите пожалуйста ваш отзыв"
    )

@main_router.message()
async def send_message(message: Message):
    info = get_user_by_username_id(username_id= message.from_user.id)
    if info[3] >= 4:
        if datetime.strptime(info[2], '%Y-%m-%d %H:%M:%S').date() == datetime.now().date():
            await message.answer(text = "лимит дневных уведомлений истрачен")
            return
        else:
            update_user_messages(username_id= message.from_user.id, date= datetime.now(), messages= 0)

    await message.bot.send_message(
        chat_id=Settings.ADMIN, 
        text=message.text
    )
    await message.answer(text = "Принято. Ваш отзыв был отправлен, благодарим)")
    update_user_messages(username_id= message.from_user.id, date= datetime.now(), messages= info[3] + 1)