import ccxt
from core.entities.candle import Candle
from data.base import MarketDataProvider

class CCXTDataProvider(MarketDataProvider):
    def __init__(self, exchange_name, symbol, timeframe):
        self.exchange = getattr(ccxt, exchange_name)()
        self.symbol = symbol
        self.timeframe = timeframe


    def get_candles(self, limit):
        raw = self.exchange.fetch_ohlcv(self.symbol, self.timeframe, limit=limit)
        
        candles = []
        for r in raw:
            candle = Candle(
                r[0],
                r[1],
                r[2],
                r[3],
                r[4],
                r[5],
            )
            candles.append(candle)

    

        return candles
