import aiogram
import services.binance_service.routers.courses


router = aiogram.Router()
router.include_router(services.binance_service.routers.courses.router)
