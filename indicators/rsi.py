def calculate_rsi_series(prices, period=14):
    rsi_values = [None] * period

    for i in range(period, len(prices)):
        gains = 0
        losses = 0

        for j in range(i - period + 1, i + 1):
            change = prices[j] - prices[j - 1]
            if change > 0:
                gains += change
            else:
                losses -= change

        if losses == 0:
            rsi = 100
        else:
            rs = gains / losses
            rsi = 100 - (100 / (1 + rs))

        rsi_values.append(round(rsi, 2))

    return rsi_values
