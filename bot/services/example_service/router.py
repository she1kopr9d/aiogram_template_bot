import aiogram
import services.example_service.routers.example

router = aiogram.Router()
router.include_router(services.example_service.routers.example.router)
