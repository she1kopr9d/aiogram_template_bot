import aiogram
import asyncio


async def loop(bot: aiogram.Bot) -> None:
    while True:
        print("reminde")
        await asyncio.sleep(60)
