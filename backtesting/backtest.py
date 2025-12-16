def run_backtest(prices, signals, stop_loss_pct=0.02, take_profit_pct=0.04):
    position = None
    entry_price = 0
    trades = []

    for i in range(len(prices)):
        price = prices[i]
        signal = signals[i]

        if signal == "BUY" and position is None:
            position = "LONG"
            entry_price = price
            stop_loss = entry_price * (1 - stop_loss_pct)
            take_profit = entry_price * (1 + take_profit_pct)

        elif position == "LONG":
            if price <= stop_loss or price >= take_profit or signal == "SELL":
                profit = price - entry_price
                trades.append(profit)
                position = None

    total_trades = len(trades)
    wins = len([t for t in trades if t > 0])
    losses = total_trades - wins
    pnl = round(sum(trades), 2)
    win_rate = round((wins / total_trades) * 100, 2) if total_trades else 0

    return {
        "total_trades": total_trades,
        "wins": wins,
        "losses": losses,
        "win_rate": win_rate,
        "pnl": pnl
    }
