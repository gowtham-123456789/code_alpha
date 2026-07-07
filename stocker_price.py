stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

num_stocks = 3  # default number of stocks to enter

for i in range(num_stocks):
    symbol = input(f"Enter stock symbol #{i + 1}: ").upper().strip()
    quantity = int(input(f"Enter quantity for {symbol}: "))

    if symbol in stock_prices:
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        total_investment += stock_prices[symbol] * quantity
        print(f"{symbol}: {quantity} shares at ${stock_prices[symbol]} each")
    else:
        print(f"{symbol} is not in the price list.")

print("\nPortfolio Summary")
for symbol, quantity in portfolio.items():
    print(f"{symbol}: {quantity} shares")

print(f"Total Investment Value: ${total_investment}")

save_result = "n"  # change to "y" to save automatically

if save_result.lower() == "y":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Portfolio Summary\n")
        for symbol, quantity in portfolio.items():
            file.write(f"{symbol}: {quantity} shares\n")
        file.write(f"Total Investment Value: ${total_investment}\n")

    print("Result saved to portfolio_summary.txt")