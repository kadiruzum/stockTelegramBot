class MACD:
    def __init__(self, fast=12, slow=26, signal=9):
        self.fast = fast
        self.slow = slow
        self.signal = signal

    def calculate(self, candles):
        closes = [c.close for c in candles]

        ema_fast = calculate_ema(closes, self.fast)
        ema_slow = calculate_ema(closes, self.slow)

        macd_line = []
        for f, s in zip(ema_fast, ema_slow):
            if f is None or s is None:
                macd_line.append(None)
            else:
                macd_line.append(f - s)

        signal_line = calculate_ema(
            [m for m in macd_line if m is not None],
            self.signal
        )

        # signal_line’ı hizala
        full_signal = [None] * (len(macd_line) - len(signal_line)) + signal_line

        histogram = []
        for m, s in zip(macd_line, full_signal):
            if m is None or s is None:
                histogram.append(None)
            else:
                histogram.append(m - s)

        return macd_line, full_signal, histogram