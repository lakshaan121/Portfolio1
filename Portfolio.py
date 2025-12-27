portfolio = {
    "AAPL": {"shares": 10, "price": 150},
    "MSFT": {"shares": 8, "price": 300},
    "GOOGL": {"shares": 2, "price": 2800}
}

risk_free_rate = 0.03
target_value = 20000
monthly_investment = 1000

total_value = 0
for stock in portfolio:
    total_value += portfolio[stock]["shares"] * portfolio[stock]["price"]

print("\nTotal Portfolio Value:", total_value)

weights = {}
for stock in portfolio:
    stock_value = portfolio[stock]["shares"] * portfolio[stock]["price"]
    
    if total_value > 0:
        weights[stock] = stock_value / total_value
    else:
        weights[stock] = 0

print("\nPortfolio Weights:")
for stock in weights:
    print(stock, ":", round(weights[stock], 2))

# 3. Determine risk level
if total_value < 5000:
    risk_level = "Low Risk"
elif total_value < 15000:
    risk_level = "Medium Risk"
else:
    risk_level = "High Risk"

print("\nRisk Level:", risk_level)

target_weight = 1 / len(portfolio)
print("\nRebalancing Decisions:")
for stock in weights:
    if weights[stock] > target_weight:
        print(stock, "→ Sell")
    elif weights[stock] < target_weight:
        print(stock, "→ Buy")
    else:
        print(stock, "→ Hold")

savings = total_value
months = 0

while savings < target_value:
    savings += monthly_investment
    months += 1

print("\nMonths needed to reach target value:", months)
print("Final Portfolio Value:", savings)
