def trade_signal(price, ma, rsi):
    """
    Generate BUY / SELL / HOLD signal
    """
    if price > ma and rsi < 70:
        return "BUY"
    elif price < ma and rsi > 30:
        return "SELL"
    else:
        return "HOLD"

