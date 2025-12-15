def calculate_rsi(prices):
    """
    Calculate Relative Strength Index (RSI)
    """
    gains = 0
    losses = 0

    for i in range(1, len(prices)):
        change = prices[i] - prices[i - 1]

        if change > 0:
            gains += change
        else:
            losses -= change

    if losses == 0:
        return 100

    rs = gains / losses
    rsi = 100 - (100 / (1 + rs))
    return round(rsi, 2)
