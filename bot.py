import os
import asyncio
from pathlib import Path

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()
BASE_DIR = Path(__file__).parent
PHOTOS_DIR = BASE_DIR / "photos"

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📚 О визуалах"), KeyboardButton(text="📸 Фотографии")],
        [KeyboardButton(text="⌨️ Команды"), KeyboardButton(text="ℹ️ О боте")],
    ],
    resize_keyboard=True,
)

WELCOME = (
    "Привет! Добро пожаловать в InfoSVisual! ✨\n\n"
    "Здесь можно узнать, что означает понятие «визуал» в K-pop, "
    "посмотреть добавленные фотографии и узнать команды.\n\n"
    "Выбери раздел в меню ниже."
)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(WELCOME, reply_markup=menu)

@dp.message(Command("help"))
@dp.message(F.text == "⌨️ Команды")
async def help_command(message: Message):
    await message.answer(
        "Доступные команды:\n"
        "/start — открыть главное меню\n"
        "/help — список команд\n"
        "/info — информация о визуалах\n"
        "/photos — фотографии\n"
        "/about — о боте"
    )

@dp.message(Command("info"))
@dp.message(F.text == "📚 О визуалах")
async def info(message: Message):
    await message.answer(
        "В K-pop словом «визуал» обычно называют участника группы, "
        "которого агентство или сама группа выделяет за внешнюю привлекательность "
        "и визуальный образ. Это не обязательно официальная позиция во всех группах."
    )

@dp.message(Command("photos"))
@dp.message(F.text == "📸 Фотографии")
async def photos(message: Message):
    images = sorted(
        p for p in PHOTOS_DIR.iterdir()
        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    )
    if not images:
        await message.answer(
            "Пока галерея пустая. Добавь фотографии в папку photos, "
            "затем перезапусти бота."
        )
        return

    for image_path in images[:10]:
        await message.answer_photo(FSInputFile(image_path))

@dp.message(Command("about"))
@dp.message(F.text == "ℹ️ О боте")
async def about(message: Message):
    await message.answer(
        "InfoSVisual — информационный бот о визуалах K-pop. "
        "Галерея пополняется фотографиями, которые добавляет владелец проекта."
    )

async def main():
    if not TOKEN:
        raise RuntimeError("Не найден BOT_TOKEN. Создай файл .env по примеру .env.example")
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
