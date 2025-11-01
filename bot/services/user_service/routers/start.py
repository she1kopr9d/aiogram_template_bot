import aiogram
import aiogram.filters
import aiogram.types
import rabbit
import services.base_service.schemas.response
import services.user_service.shemas.user

router = aiogram.Router()


@router.message(aiogram.filters.Command("start"))
async def start_handler(message: aiogram.types.Message):
    answer: services.base_service.schemas.response.DefaultResponse = (
        await rabbit.broker.rpc(
            data=services.user_service.shemas.user.CreateTelegramUser(
                telegram_id=message.from_user.id,
                username=message.from_user.username,
            ),
            queue_name="telegram_user_service.create_user",
            response_mode=services.base_service.schemas.response.DefaultResponse,
        )
    )
    if answer.status == "ok":
        await message.answer("Добро пожаловать")
    else:
        await message.answer("И сново здравствуй")
