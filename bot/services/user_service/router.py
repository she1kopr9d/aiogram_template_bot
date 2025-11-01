import aiogram
import services.user_service.routers.start

router = aiogram.Router()
router.include_router(services.user_service.routers.start.router)
