prices = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 330}
total = 0
report = []

print("Available stocks:", list(prices.keys()))
while True:
    name = input("Stock name (or 'done'): ").upper()
    if name == "DONE":
        break
    if name not in prices:
        print("Stock not found!")
        continue
    qty = int(input("Quantity: "))
    value = prices[name] * qty
    total += value
    report.append(f"{name} x {qty} = ${value}")

report.append(f"Total Investment: ${total}")
print("\n".join(report))

with open("portfolio.txt", "w") as f:
    f.write("\n".join(report))
print("Saved to portfolio.txt")