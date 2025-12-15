def calculate_position_size(entry_price, stop_loss, risk_amount):
    """
    Calculate quantity based on risk per trade
    """
    risk_per_unit = entry_price - stop_loss

    if risk_per_unit <= 0:
        return 0

    quantity = risk_amount / risk_per_unit
    return int(quantity)
