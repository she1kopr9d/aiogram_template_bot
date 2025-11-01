import httpx


async def get_course_candle(
    symbol: str = "BTCUSDT",
    interval: str = "1m",
    limit: int = 10,
) -> list:
    url: str = "https://api.binance.com/api/v3/klines"
    params: dict = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit,
    }
    async with httpx.AsyncClient() as session:
        response = await session.get(
            url=url,
            params=params,
        )
        response.raise_for_status()
        data = response.json()
        return data
