# == another ==
import aiogram
import asyncio

# == own ==
import config

# == == services == ==
import services.reminder.main

# == == == routers == == ==
import services.example.router


async def main() -> None:
    if not config.settings.telegram_bot.TELEGRAM_TOKEN:
        raise RuntimeError("BOT_TOKEN is not set")
    token = config.settings.telegram_bot.TELEGRAM_TOKEN
    bot = aiogram.Bot(token=token)
    dp = aiogram.Dispatcher()
    dp.include_router(services.example.router.router)
    asyncio.create_task(services.reminder.main.loop(bot))
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


if __name__ == "__main__":
    asyncio.run(main())
