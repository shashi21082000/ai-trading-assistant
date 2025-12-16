import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request
import yfinance as yf

from indicators.moving_average import moving_average
from indicators.rsi import calculate_rsi_series
from strategy.strategy_logic import generate_signals
from risk_management.risk import calculate_risk
from backtesting.backtest import run_backtest

app = Flask(__name__)


def get_real_stock_data(symbol):
    stock = yf.Ticker(symbol)
    hist = stock.history(period="3mo")
    return hist["Close"].tolist()


@app.route("/", methods=["GET", "POST"])
def index():
    symbol = request.form.get("symbol", "AAPL")

    prices = get_real_stock_data(symbol)
    current_price = prices[-1]

    # MA series
    ma_series = []
    window = 5
    for i in range(len(prices)):
        if i + 1 < window:
            ma_series.append(None)
        else:
            ma_series.append(sum(prices[i + 1 - window:i + 1]) / window)

    # RSI series
    rsi_series = calculate_rsi_series(prices)

    # Signals
    signals = generate_signals(prices, ma_series, rsi_series)
    signal = signals[-1]

    # Risk
    risk = calculate_risk(100000)

    # Backtest
    backtest = run_backtest(prices, signals)

    return render_template(
        "index.html",
        symbol=symbol,
        price=round(current_price, 2),
        ma=round(ma_series[-1], 2),
        rsi=rsi_series[-1],
        signal=signal,
        risk=risk,
        prices=prices,
        ma_series=ma_series,
        backtest=backtest
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


