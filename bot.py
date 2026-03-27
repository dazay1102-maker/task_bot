import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Вствить сюда токен, который даст @BotFather в Telegram
API_TOKEN = 'ВАШ_ТОКЕН_ЗДЕСЬ'

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

tasks = []

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я твой Task-бот. \nНапиши /add [текст], чтобы добавить задачу.")

@dp.message(Command("add"))
async def cmd_add(message: types.Message):
    task = message.text.replace("/add ", "")
    tasks.append(task)
    await message.answer(f"✅ Добавлено: {task}")

@dp.message(Command("list"))
async def cmd_list(message: types.Message):
    if not tasks:
        await message.answer("Список задач пуст.")
    else:
        await message.answer("Твои задачи:\n" + "\n".join(f"- {t}" for t in tasks))

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())