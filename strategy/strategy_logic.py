def generate_signals(prices, ma_series, rsi_series):
    signals = []

    for i in range(len(prices)):
        if ma_series[i] is None or rsi_series[i] is None:
            signals.append("HOLD")
            continue

        price = prices[i]
        ma = ma_series[i]
        rsi = rsi_series[i]

        if price > ma and rsi < 60:
            signals.append("BUY")
        elif rsi > 70:
            signals.append("SELL")
        else:
            signals.append("HOLD")

    return signals


