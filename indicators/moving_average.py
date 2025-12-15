def moving_average(prices, period):
    """
    Calculate simple moving average
    """
    if len(prices) < period:
        return None

    return sum(prices[-period:]) / period
