def validate_order_input(symbol, side, order_type, quantity, price=None, stop_price=None, current_price=None):
    errors = []
    
    if not symbol or not isinstance(symbol, str) or len(symbol) < 3:
        errors.append("Invalid Symbol: Must be alphanumeric (e.g., BTCUSDT).")
    
    if side.upper() not in ["BUY", "SELL"]:
        errors.append("Invalid Side: Must be 'BUY' or 'SELL'.")
        
    if order_type.upper() not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        errors.append("Invalid Order Type: Supported types are MARKET, LIMIT, STOP_MARKET.")

    if quantity <= 0:
        errors.append("Quantity must be a positive number.")

    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        errors.append("Price is required and must be positive for LIMIT orders.")

    if order_type.upper() == "STOP_MARKET" and (stop_price is None or stop_price <= 0):
        errors.append("Stop Price is required and must be positive for STOP_MARKET orders.")

    check_price = price if order_type.upper() == "LIMIT" else current_price
    
    if check_price and quantity:
        notional_value = float(check_price) * float(quantity)
        if notional_value < 100:
            errors.append(f"Notional Value Error: Estimated order value is {notional_value:.2f} USDT. "
                          f"Binance Testnet requires a minimum of 100 USDT.")

    return errors