
import csv

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOGL": 150,
    "AMZN": 200
}

# Store purchased stocks
portfolio = []

# Calculate total investment
total_investment = 0

print("======================================")
print("       STOCK PORTFOLIO TRACKER")
print("======================================")

# Display available stocks
print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Get number of stocks
num_stocks = int(input("\nHow many stocks do you want to enter? "))

# Get stock details
for i in range(num_stocks):

    print("\nEnter details for stock", i + 1)

    stock_name = input("Enter stock symbol: ").upper().strip()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        portfolio.append([
            stock_name,
            price,
            quantity,
            investment
        ])

        print("Stock added successfully!")

    else:
        print("Stock not available!")

# Display portfolio summary
print("\n========== PORTFOLIO SUMMARY ==========")

print("Stock\tPrice\tQuantity\tValue")

for item in portfolio:
    print(item[0], "\t", item[1], "\t",
          item[2], "\t\t", item[3])

print("---------------------------------------")
print("Total Investment: $", total_investment)

# Save portfolio to CSV file
with open("portfolio.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Stock Name",
        "Price",
        "Quantity",
        "Investment Value"
    ])

    writer.writerows(portfolio)

    writer.writerow([])
    writer.writerow(["Total Investment", "", "", total_investment])

print("\nPortfolio saved successfully!")
print("File name: portfolio.csv")

print("\nThank you for using Stock Portfolio Tracker!")
