import ccxt
import pandas as pd

exchange = ccxt.binance({
    "enableRateLimit": True
})


def fetch_market_data(pair: str, timeframe: str = "1h", limit: int = 500):
    """
    Получает исторические данные OHLCV с Binance (без ключей).
    Возвращает DataFrame.
    """
    try:
        print(f"📥 Получаю данные {pair} ({timeframe})...")
        data = exchange.fetch_ohlcv(pair, timeframe=timeframe, limit=limit)
        df = pd.DataFrame(data, columns=["timestamp", "open", "high", "low", "close", "volume"])
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        return df
    except Exception as e:
        print(f"⚠️ Ошибка получения данных: {e}")
        return pd.DataFrame()
