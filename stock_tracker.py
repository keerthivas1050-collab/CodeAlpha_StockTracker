stock_prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140}

total_investment = 0

while True:
    name = input("Enter stock name (or 'done'): ").upper()

    if name == "DONE":
        break

    if name not in stock_prices:
        print("Stock not available\n")
        continue

    quantity = int(input("Enter quantity: "))
    value = stock_prices[name] * quantity
    total_investment += value
    print("Added:", value, "\n")

print("Total Investment:", total_investment)
stock_prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140}

total_investment = 0
lines = []

while True:
    name = input("Enter stock name (or 'done'): ").upper()

    if name == "DONE":
        break

    if name not in stock_prices:
        print("Stock not available\n")
        continue

    quantity = int(input("Enter quantity: "))
    value = stock_prices[name] * quantity
    total_investment += value
    lines.append(f"{name}: {quantity} x {stock_prices[name]} = {value}")
    print("Added:", value, "\n")

print("Total Investment:", total_investment)

with open("portfolio.txt", "w") as f:
    for line in lines:
        f.write(line + "\n")
    f.write("Total Investment: " + str(total_investment))

print("Saved to portfolio.txt")