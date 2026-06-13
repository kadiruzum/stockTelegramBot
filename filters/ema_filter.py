from core.indicators.ema import EMA

class EMAFilter:
    def __init__(self, period):
        self.ema_calc = EMA(period)

    def get_trend_status(self, candles):
       
        ema_series = self.ema_calc.calculate(candles)
        
        last_close = candles[-2].close
        last_ema_value = ema_series.iloc[-2]

        return last_close > last_ema_value