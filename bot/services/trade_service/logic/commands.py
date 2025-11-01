# from services.ai_service.analyzer import analyze_market
# from services.ai_service.decision_maker import make_decision
# from services.trade_service.executor import execute_trade
# from services.trade_service.portfolio import load_portfolio
# from services.data_service.fetcher import fetch_market_data

import services.ai_service.logic.analyzer
import services.data_service.logic.fetcher
import services.ai_service.logic.decision_maker


async def analyze_cmd(message):
    """
    Команда /analyze BTC/USDT
    Получает пару, достаёт последние свечи и отправляет их в нейросеть.
    """
    try:
        args = message.text.split()
        if len(args) < 2:
            await message.answer("⚠️ Укажи пару: /analyze BTC/USDT")
            return
        pair = args[1].upper()
        await message.answer(f"📥 Получаю данные по {pair}...")
        df = services.data_service.logic.fetcher.fetch_market_data(pair, "1h")
        if df.empty:
            await message.answer("❌ Не удалось получить рыночные данные. Возможно, пара указана неверно.")
            return
        await message.answer("🧠 Анализирую рынок, подожди немного...")
        result = await services.ai_service.logic.analyzer.analyze_market(df, pair, "1h")
        await message.answer(f"📊 Анализ {pair} (таймфрейм 1h):\n\n{result}")
        return pair, result
    except Exception as e:
        await message.answer(f"⚠️ Ошибка при анализе: {e}")


async def trade_cmd(message):
    """
    Команда /trade BTC/USDT
    Анализирует рынок, принимает решение и обновляет тестовый портфель
    """
    try:
        analysis, pair = await analyze_cmd(message)
        decision_maker = (
            services.ai_service.logic.decision_maker.DecisionMaker(
                mode=services.ai_service.logic.decision_maker.Mode.TEST,
            )
        )
        action = await decision_maker.make_decision(analysis, pair)
        await message.answer(
            f"💼 Решение по {pair}: {action}\n\nАнализ:\n{analysis}"
        )

    except Exception as e:
        await message.answer(f"⚠️ Ошибка в торговом цикле: {e}")


async def portfolio_cmd(message):
    # portfolio = load_portfolio()
    # await message.answer(f"💼 Текущий портфель:\n{portfolio}")
    pass
