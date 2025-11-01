import aiogram
import services.trade_service.routers.commands

router = aiogram.Router()
router.include_router(services.trade_service.routers.commands.router)
