import time
from datetime import datetime
from filters.ema_filter import EMAFilter


class LiveRunner:
    def __init__(self, balance, provider, strategy, ema_filter, interval_sec, notifier=None):
        self.provider = provider
        self.strategy = strategy
        self.interval_sec = interval_sec
        self.ema_filter = EMAFilter(ema_filter)

        self.balance = balance
        self.position = None
        self.position_size = 0
        self.entry_price = None
        self.stop_loss = None
        self.take_profit = None

        self.last_candle_time = None
        self.running = True

        self.notifier = notifier

    # ---------------- LOG ---------------- #

    def log(self, text):
        print(text)
        if self.notifier:
            self.notifier(text)

    # ---------------- CORE FINANCE ---------------- #

    def calculate_unrealized_pnl(self, price):
        if self.position == "LONG":
            return self.position_size * (price - self.entry_price)
        elif self.position == "SHORT":
            return self.position_size * (self.entry_price - price)
        return 0

    def realize_pnl_and_close(self, price):
        pnl = self.calculate_unrealized_pnl(price)
        self.balance += pnl

        self.position = None
        self.position_size = 0
        self.entry_price = None
        self.stop_loss = None
        self.take_profit = None

        return pnl

    # ---------------- POSITION OPEN ---------------- #

    def open_position(self, side, price, ema13):
        self.position = side
        self.entry_price = price
        self.position_size = self.balance / price

        if side == "LONG":
            self.stop_loss = ema13
            self.take_profit = price + (price - ema13) * 2
        else:
            self.stop_loss = ema13
            self.take_profit = price - (ema13 - price) * 2

        self.log(
            f"📈 {self.provider.symbol} {side} OPENED\n"
            f"Entry: {price:.2f}\n"
            f"SL (EMA13): {self.stop_loss:.2f}\n"
            f"TP: {self.take_profit:.2f}"
        )

    # ---------------- MAIN LOOP ---------------- #

    def start(self, limit=200):
        self.log("🚀 Trade bot başladı")

        while self.running:
            candles = self.provider.get_candles(limit)
            latest_closed = candles[-2]
            live = candles[-1]

            if latest_closed.timestamp != self.last_candle_time:
                self.last_candle_time = latest_closed.timestamp
                self.on_new_candle(candles)

            # ---- LIVE SL / TP ----
            if self.position == "LONG":
                if live.close <= self.stop_loss or live.close >= self.take_profit:
                    pnl = self.realize_pnl_and_close(live.close)
                    self.log(f"❌ LONG CLOSED | PnL: {pnl:.2f} | Balance: {self.balance:.2f}")

            elif self.position == "SHORT":
                if live.close >= self.stop_loss or live.close <= self.take_profit:
                    pnl = self.realize_pnl_and_close(live.close)
                    self.log(f"❌ SHORT CLOSED | PnL: {pnl:.2f} | Balance: {self.balance:.2f}")

            time.sleep(self.interval_sec)

    # ---------------- STRATEGY HANDLER ---------------- #

    def on_new_candle(self, candles):
        signal = self.strategy.generate_signal(candles)
        trade_price = candles[-2].close

        ema13_series = self.strategy.slow_ema.calculate(candles)
        ema13 = ema13_series[-2]

        # None koruması (çok önemli)
        if ema13 is None:
            return

        if self.position is None:
            if signal == "BUY":
                self.open_position("LONG", trade_price, ema13)

            elif signal == "SELL":
                self.open_position("SHORT", trade_price, ema13)

        else:
            self.log("⏳ Pozisyon devam ediyor")
