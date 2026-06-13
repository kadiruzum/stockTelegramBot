class EMA:
    def __init__(self, period):
        self.period = period
        self.multiplier = 2 / (period + 1)

    def calculate(self, candles):
        closes = [c.close for c in candles]

        ema_values = []
        ema = sum(closes[:self.period]) / self.period

        ema_values.append(ema)

        for price in closes[self.period:]:
            ema = (price - ema) * self.multiplier + ema
            ema_values.append(ema)

        return [None] * (self.period - 1) + ema_values