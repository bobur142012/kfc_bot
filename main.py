import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

TOKEN = '8648487078:AAFEjGjLpHA0KIGc8jmYjaknDS3-Z_AhQz8'
bot = Bot(token=TOKEN)
dp = Dispatcher()

menu_keyboard = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text="O'zbek tili")],
        [KeyboardButton(text="Rus tili"), KeyboardButton(text="Ingliz tili")],
    ], resize_keyboard=True
)

option_kb = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text='Option 1'), KeyboardButton(text='Option 2')],
        [KeyboardButton(text='Back')]
    ], resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Uchta tildan birini tanlang", reply_markup=option_kb)


@dp.message(F.text == 'kombo 1')
async def menu_handler(message: Message):
    await message.answer('Kombo 1 Narxi: 45000 som, cola 0,5 va kfc!', reply_markup=option_kb)

@dp.message(F.text == 'kombo 2')
async def menu_handler(message: Message):
    await message.answer('Kombo 2 Narxi: 65000 som, cola 1l burger!', reply_markup=option_kb)
        
@dp.message(F.text == 'kombo 3')
async def menu_handler(message: Message):
    await message.answer('Kombo 3 Narxi: 70000 som, cola 0,5 fri va chizburger!', reply_markup=option_kb)
    

@dp.message(F.text == 'Back')
async def back_handler(message: Message):
    await message.answer('Options', reply_markup=menu_keyboard)


async def main():
    await dp.start_polling(bot)
    
if __name__ == '__main__':
    asyncio.run(main())
