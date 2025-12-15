def calculate_risk(capital, risk_percent=2):
    """
    Calculate max risk per trade based on capital
    """
    risk_amount = (capital * risk_percent) / 100
    return risk_amount
