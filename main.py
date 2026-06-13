from data.ccxt_provider import CCXTDataProvider
from core.strategy.ema_crossover import EMACrossoverStrategy
from core.backtest.backtester import Backtester
from live.runner import LiveRunner
from tg_bot.bot import start_telegram_bot, notify


def main():

    balance = 100000  # başlangıç sermayesi
    ema_filter = 55
    interval_sec = 1

    provider = CCXTDataProvider("binance", "ETH/USDT", "1h")
    strategy = EMACrossoverStrategy(5, 8, 13)

    runner = LiveRunner(balance, provider, strategy, ema_filter, interval_sec, notifier=notify)

    start_telegram_bot("8299057434:AAFdUU6KTPAzg6SMOZAO2IPz4KI4AAxJHiQ", runner)

if __name__ == "__main__":
    main()
