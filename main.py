from data.stock_data import get_stock_data
from indicators.moving_average import moving_average
from indicators.rsi import calculate_rsi
from strategy.strategy_logic import trade_signal
from risk_management.risk import calculate_risk
from risk_management.position_sizing import calculate_position_size

prices = get_stock_data()
current_price = prices[-1]

ma_5 = moving_average(prices, 5)
rsi = calculate_rsi(prices)

signal = trade_signal(current_price, ma_5, rsi)

capital = 100000
risk_amount = calculate_risk(capital)

stop_loss = current_price * 0.98  # 2% SL
quantity = calculate_position_size(current_price, stop_loss, risk_amount)

print("Current Price:", current_price)
print("5-Day MA:", ma_5)
print("RSI:", rsi)
print("Trade Signal:", signal)

if signal == "BUY":
    print("Stop Loss:", stop_loss)
    print("Quantity to Buy:", quantity)
else:
    print("No trade taken")


