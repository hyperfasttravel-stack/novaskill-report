import re
import asyncio
import aiohttp
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

BOT_TOKEN = "ВСТАВЬ_СЮДА_ПОЛНЫЙ_ТОКЕН"
GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbxeWxyoSFPCNJQFDGYIHK3ZfT2sjlaSG-pVWDQx11iTyGAlc9J6cCxztY65i_omf4OGEA/exec"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

EMAIL_REGEX = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Отправь мне любой email, и я запишу его в базу данных.")

@dp.message()
async def handle_email(message: Message):
    text = (message.text or "").strip()
    if re.match(EMAIL_REGEX, text):
        async with aiohttp.ClientSession() as http_session:
            async with http_session.post(GOOGLE_SCRIPT_URL, json={"email": text}) as resp:
                if resp.status == 200:
                    await message.answer(f"✅ Email {text} успешно добавлен в таблицу!")
                else:
                    await message.answer("❌ Ошибка записи. Попробуйте позже.")
    else:
        await message.answer("⚠️ Это не похоже на email. Пример: test@mail.ru")

async def main():
    await dp.start_polling(bot)

import nest_asyncio
nest_asyncio.apply()

try:
    asyncio.get_event_loop().run_until_complete(main())
except RuntimeError:
    asyncio.run(main())
