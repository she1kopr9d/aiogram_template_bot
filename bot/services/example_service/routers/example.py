import aiogram
import aiogram.filters
import aiogram.types
import rabbit
import httpx
import services.example_service.shemas
import config


router = aiogram.Router()


@router.message(aiogram.filters.Command("example"))
async def example_handler(message: aiogram.types.Message):
    await message.answer("Example message")
    reply1 = await rabbit.broker.rpc(
        data={"x": 5, "y": 7},
        queue_name="math.add",
    )
    reply2 = await rabbit.broker.rpc(
        data={"x": 5, "y": 7},
        queue_name="math.mul",
    )
    await message.answer(f"➕ Результат сложения: {reply1}")
    await message.answer(f"✖️  Результат умножения: {reply2}")


@router.message(aiogram.filters.Command("ping"))
async def ping_handler(message: aiogram.types.Message):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                url="http://fastapi-app:8000/bot/ping",
                headers={
                    "X-Bot-Token": config.settings.TELEGRAM_TOKEN,
                },
            )
            response.raise_for_status()

            result = response.json()
            await message.answer(result["details"])
        except Exception:
            pass


@router.message(lambda m: not m.text.startswith("/") if m.text else False)
async def once_request_handler(message: aiogram.types.Message):
    result: services.example_service.shemas.OnceResponse = (
        await rabbit.broker.rpc(
            data=services.example_service.shemas.OnceRequest(
                message=message.text,
            ),
            queue_name="ai_service.once_request",
            response_mode=services.example_service.shemas.OnceResponse,
            timeout=600.0,
        )
    )
    if result.status == "ok":
        await message.answer(result.answer)
    else:
        await message.answer(result.details)
