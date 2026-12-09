import asyncio

import structlog
from structlog.typing import FilteringBoundLogger

from aiogram import Bot, Dispatcher
from bot.config import Settings
from bot.handlers import get_routers
from bot.logging_config import get_structlog_config

logger: FilteringBoundLogger = structlog.get_logger()

async def main() -> None:
    #чтение конфига (toml-file или env vars - не важно)
    settings = Settings()
    #конфигурирование логгера
    structlog.configure(**get_structlog_config(settings.logs))

    #создание объекта бота. обязательный аргумент token - читаем токен
    #из конфига. Так как токен помечен как SecretStr, то надо
    #дополнительно вызвать get_secret_value
    bot = Bot(
        token=settings.bot_token
    )

    #создание объекта диспетчера и привязка роутеров
    dp = Dispatcher()
    #небольшой лайфхак: include_routers() принимает на вход
    #произвольное кол-во аргументов
    #get_routers() возвращает список [A, B, C, ...]
    #и этот список будет передан как набор аргументов:
    #include_routers(A, B, C, ...)
    dp.include_routers(*get_routers())

    #запуск бота в режиме поллинга
    await logger.ainfo("Starting polling...")
    try:
        await dp.start_polling(bot)
    finally:
        await logger.ainfo("Bot stopped")


asyncio.run(main())