import aiogram
import aiogram.filters
import aiogram.types
import services.trade_service.logic.commands

router = aiogram.Router()


@router.message(aiogram.filters.Command("analyze"))
async def analyze(message: aiogram.types.Message):
    await services.trade_service.logic.commands.analyze_cmd(message)


@router.message(aiogram.filters.Command("trade"))
async def trade(message: aiogram.types.Message):
    await services.trade_service.logic.commands.trade_cmd(message)


@router.message(aiogram.filters.Command("portfolio"))
async def portfolio(message: aiogram.types.Message):
    await services.trade_service.logic.commands.portfolio_cmd(message)
