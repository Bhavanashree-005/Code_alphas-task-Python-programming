# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 320,
    "GOOG": 140,
    "AMZN": 135
}

portfolio = {}  # to store user input (stock: quantity)

print("📈 Welcome to the Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("⚠ Stock not found. Please try again.")
        continue

    try:
        qty = int(input(f"Enter quantity of {stock}: "))
        if qty < 0:
            print("⚠ Quantity must be positive!")
            continue
        portfolio[stock] = portfolio.get(stock, 0) + qty
    except ValueError:
        print("⚠ Please enter a valid number!")

# Calculate total investment
total_value = 0
print("\n📝 Your Portfolio Summary:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock}: {qty} shares × ${price} = ${value}")

print(f"\n💰 Total Investment Value = ${total_value}")

# Option to save results
save_choice = input("\nDo you want to save results? (txt/csv/no): ").lower()

if save_choice == "txt":
    with open("portfolio.txt", "w") as f:
        f.write("Stock Portfolio Summary\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            f.write(f"{stock}: {qty} shares × ${price} = ${value}\n")
        f.write(f"\nTotal Investment Value = ${total_value}\n")
    print("✅ Results saved to portfolio.txt")

elif save_choice == "csv":
    import csv
    with open("portfolio.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            writer.writerow([stock, qty, price, value])
        writer.writerow(["TOTAL", "", "", total_value])
    print("✅ Results saved to portfolio.csv")

else:
    print("❌ Results not saved.")
