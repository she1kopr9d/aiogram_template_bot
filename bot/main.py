import asyncio
import logging

import deps
import rabbit
import services.example_service.router
import services.user_service.router
import services.binance_service.router
import services.trade_service.router

logging.basicConfig(level=logging.INFO)


async def main():
    deps.dp.include_router(services.example_service.router.router)
    deps.dp.include_router(services.user_service.router.router)
    deps.dp.include_router(services.binance_service.router.router)
    deps.dp.include_router(services.trade_service.router.router)
    async with rabbit.broker:
        await rabbit.broker.start()
        await deps.dp.start_polling(deps.bot)


if __name__ == "__main__":
    asyncio.run(main())
