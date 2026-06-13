class Backtester:
    def __init__(self, initial_balance):
        self.balance = initial_balance
        self.position = None  
        self.entry_price = None

    def run(self, candles, strategy):
        for i in range(len(candles)):
            window = candles[:i+1]
            signal = strategy.generate_signal(window)
            self.handle_signal(signal, candles[i])
        

    def handle_signal(self, signal, candle):
        if signal == "BUY" and self.position is None:
            self.position = "LONG"
            self.entry_price = candle.close
            print(f"BUY at {candle.close}")
        
        if signal == "SELL" and self.position is None:
            self.position = "SHORT"
            self.entry_price = candle.close
            print(f"SELL at {candle.close}")

        if signal == "SELL" and self.position == "SHORT":
            profit = self.entry_price - candle.close
            self.balance += profit
            self.position = None
            self.entry_price = None
            print(f"SELL at {candle.close} | Profit: {profit}")

        
        elif signal == "SELL" and self.position == "LONG":
            profit = candle.close - self.entry_price
            self.balance += profit
            self.position = None
            self.entry_price = None
            print(f"SELL at {candle.close} | Profit: {profit}")



