from abc import ABC, abstractmethod

class MarketDataProvider(ABC):
    @abstractmethod
    def get_candles(self, symbol, timeframe, limit):
        pass
