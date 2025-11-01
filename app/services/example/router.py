import aiogram

import services.example.routers.example


router: aiogram.Router = aiogram.Router()
router.include_router(
    services.example.routers.example.router,
)
