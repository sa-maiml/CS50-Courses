import re
import sys
import alpaca
import os
import pyfiglet


def main():
    # pyfiglet
    print(pyfiglet.figlet_format("Broker System"))
    print("Hello, user! Welcome to the broker!")
    print("-" * 50)

    try:
        user_input = int(input("How much money do you want to deposit? $"))
    except ValueError:
        print("Invalid amount. Exiting.")
        sys.exit(1)

    print("-" * 50)
    print(f"Balance: ${user_input}")
    print("Select your action.")
    print("-" * 50)

    # Inputs
    raw_ticker = input("Ticker: ")
    try:
        ticker = validate_ticker(raw_ticker)
    except ValueError as e:
        print(f"FAIL: {e}")
        sys.exit(1)

    action = input("Action (buy/sell): ").lower().strip()

    raw_shares = input("Number of Shares: ")
    try:
        shares = validate_shares(raw_shares)
    except ValueError as e:
        print(f"FAIL: {e}")
        sys.exit(1)

    # Get price and return price
    price = fetch_live_price(ticker=ticker)

    if calculate_order(user_input, price, action, shares):
        if action == "buy":
            print(
                f"SUCCESS: Bought {shares} shares of {ticker} for ${price * shares}!")
        elif action == "sell":
            print(
                f"SUCCESS: Sold {shares} shares of {ticker} for ${price * shares}!")
    else:
        print("FAIL: Was not able to set order.")

    sys.exit()


def fetch_live_price(ticker):
    alpaca_key = os.environ.get("ALPACA_API_KEY")
    secret_key = os.environ.get("ALPACA_SECRET_KEY")

    if not alpaca_key or not secret_key:
        return 150.00  # If API does not work, make fake price

    try:
        client = alpaca.data.historical.StockHistoricalDataClient(
            alpaca_key, secret_key)
        request = alpaca.data.requests.StockLatestTradeRequest(
            symbol_or_symbols=ticker)
        trade_response = client.get_stock_latest_trade(request)
        return trade_response[ticker].price
    except Exception:
        return 150.00


def calculate_order(balance, price, action, shares):
    if action == "buy":
        if balance < price * shares:
            print("You don't have enough money to do that!")
            return False
        return True
    elif action == "sell":
        return True
    return False


def validate_ticker(ticker):
    clean_ticker = ticker.strip().upper()
    if not re.match(r"^[A-Z]{1,5}$", clean_ticker):
        raise ValueError("Ticker must be 1-5 alphabetical characters.")
    return clean_ticker


def validate_shares(shares_str):
    if not shares_str.isdigit() or int(shares_str) <= 0:
        raise ValueError("Shares must be a positive integer.")
    return int(shares_str)


if __name__ == "__main__":
    main()
