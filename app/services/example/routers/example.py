import aiogram
import aiogram.types
import aiogram.filters


router: aiogram.Router = aiogram.Router()


@router.message(aiogram.filters.Command("example"))
async def example_cmd(message: aiogram.types.Message) -> None:
    await message.answer(
        f"Пользователь сказал: {message.text}",
    )
