from core.strategy.base import Strategy
from core.indicators.ema import EMA

class EMACrossoverStrategy(Strategy):
    def __init__(self, fast, mid, slow):
        self.fast_ema = EMA(fast)
        self.mid_ema = EMA(mid)
        self.slow_ema = EMA(slow)

    def generate_signal(self, candles):
        fast = self.fast_ema.calculate(candles)
        mid = self.mid_ema.calculate(candles)
        slow = self.slow_ema.calculate(candles)

        # None kontrolü (çok önemli)
        if fast[-2] is None or mid[-2] is None or slow[-2] is None:
            return None

        # BUY
        if fast[-2] > mid[-2] > slow[-2]:
            print("buy dönmeli")
            return "BUY"

        # SELL
        elif fast[-2] < mid[-2] < slow[-2]:
            print("sell dönmeli")
            return "SELL"
            