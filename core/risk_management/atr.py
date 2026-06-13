class ATR:
    def __init__(self, period=14):
        self.period = period
        self.tr_values = []
        self.prev_close = None
        self.atr = None

    def true_range(self, candle):
        if self.prev_close is None:
            return candle.high - candle.low
        
        return max(
            candle.high - candle.low,
            abs(self.prev_close - candle.high),
            abs(self.prev_close - candle.low)
        )
    
    
    def update_atr(self, candle):
        tr = self.true_range(candle)
        self.tr_values.append(tr)

        if(len(self.tr_values) == self.period):
            self.atr = sum(self.tr_values) / self.period

        elif(len(self.tr_values) > self.period):
            self.atr = ((self.atr * (self.period - 1)) + tr) / self.period

        self.prev_close = candle.close
        return self.atr
    

    
