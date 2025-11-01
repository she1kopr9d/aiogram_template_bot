import asyncio
import httpx
import aiogram
import aiogram.filters
import aiogram.types
import rabbit

import services.example_service.shemas
import services.binance_service.logic.get_course
import services.binance_service.promts.promt_1


router = aiogram.Router()


@router.message(aiogram.filters.Command("course"))
async def course_handle(
    message: aiogram.types.Message,
) -> None:
    try:
        data = (
            await services.binance_service.logic.get_course.get_course_candle()
        )
        await message.answer(str(data))
    except Exception as e:
        await message.answer(f"Произошла ошибка: {str(e)}")


@router.message(aiogram.filters.Command("signal"))
async def signal_handler(
    message: aiogram.types.Message,
) -> None:
    try:
        data = (
            await services.binance_service.logic.get_course.get_course_candle(
                limit=1000
            )
        )
        result: services.example_service.shemas.OnceResponse = (
            await rabbit.broker.rpc(
                data=services.example_service.shemas.OnceRequest(
                    message=services.binance_service.promts.promt_1.promt_candle(
                        data
                    ),
                ),
                queue_name="ai_service.once_request",
                response_mode=services.example_service.shemas.OnceResponse,
                timeout=600.0,
            )
        )
        if result.status == "ok":
            await message.answer(f"Close: {data[-1][4]}\n" + result.answer)
        else:
            await message.answer(result.details)
    except Exception as e:
        await message.answer(f"Произошла ошибка: {str(e)}")


@router.message(aiogram.filters.Command("signal_2"))
async def signal_2_handler(
    message: aiogram.types.Message,
) -> None:
    try:
        data = (
            await services.binance_service.logic.get_course.get_course_candle(
                limit=1000
            )
        )
        result: services.example_service.shemas.OnceResponse = (
            await rabbit.broker.rpc(
                data=services.example_service.shemas.OnceRequest(
                    message=services.binance_service.promts.promt_1.promt_candle_2(
                        data
                    ),
                ),
                queue_name="ai_service.once_request",
                response_mode=services.example_service.shemas.OnceResponse,
                timeout=600.0,
            )
        )
        if result.status == "ok":
            await message.answer(f"Close: {data[-1][4]}\n" + result.answer)
        else:
            await message.answer(result.details)
    except Exception as e:
        await message.answer(f"Произошла ошибка: {str(e)}")


@router.message(aiogram.filters.Command("s3"))
async def signal_3_handler(
    message: aiogram.types.Message,
) -> None:
    try:
        data = (
            await services.binance_service.logic.get_course.get_course_candle(
                limit=250
            )
        )
        print(data)
        result: services.example_service.shemas.OnceResponse = (
            await rabbit.broker.rpc(
                data=services.example_service.shemas.OnceRequest(
                    message=services.binance_service.promts.promt_1.promt_candle_3(
                        data
                    ),
                ),
                queue_name="ai_service.once_request",
                response_mode=services.example_service.shemas.OnceResponse,
                timeout=600.0,
            )
        )
        if result.status == "ok":
            await message.answer(result.answer)
            await asyncio.sleep(5*60)
            data = (
                await services.binance_service.logic.get_course.get_course_candle(
                    limit=1
                )
            )
            await message.answer(f"Сделка закрылась на стоимосте {data[-1][4]}")
        else:
            await message.answer(result.details)
    except Exception as e:
        await message.answer(f"Произошла ошибка: {str(e)}")