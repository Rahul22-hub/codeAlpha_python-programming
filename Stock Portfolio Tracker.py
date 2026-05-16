# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total_investment = 0

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

# Number of stocks user wants to enter
n = int(input("\nHow many stocks do you want to buy? "))

# File to save results
file = open("portfolio.txt", "w")

file.write("Stock Portfolio Summary\n")
file.write("------------------------\n")

# Input stock details
for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print("Investment in", stock_name, "=", investment)

        file.write(f"{stock_name} - Quantity: {quantity}, Investment: {investment}\n")
    else:
        print("Stock not available!")

# Display total investment
print("\nTotal Investment Value =", total_investment)

file.write(f"\nTotal Investment Value = {total_investment}")
file.close()

print("Portfolio saved in portfolio.txt")
