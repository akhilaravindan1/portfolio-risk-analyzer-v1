import statistics 

print("===== PORTFOLIO RISK ANALYZER =====")


number_of_stocks = int(input("How many stocks are in your portfolio? "))
risk_free_rate = float(input("\nEnter the risk-free rate (%): "))

portfolio = []

for i in range(number_of_stocks):

    stock = input("Enter stock name: ")
    investment = float(input("How much money did you invest in this stock? "))
    initial_price = float(input("What was the initial stock price? " ))
    final_price = float(input("What is the current stock price? "))

    portfolio.append([stock, investment, initial_price, final_price])


total_investment = 0

for stock in portfolio:
    total_investment = total_investment + stock[1]

print("\n\nTotal Investment:", total_investment)

returns=[]

portfolio_return=0
for stock in portfolio:

    weight = (stock[1] / total_investment) * 100

    return_percentage = ((stock[3] - stock[2]) / stock[2]) * 100
    returns.append(return_percentage)
    
    portfolio_return=portfolio_return + (weight / 100) * return_percentage

    if weight<20:
        concentration = "Low"
    elif weight<= 45:
        concentration = "Moderate"
    else:
        concentration = "High"

    

    print("\nStock:", stock[0])
    print("Portfolio Weight/concentration:", round(weight, 2), "%")
    print("Concentration Risk:", concentration)
    print("Return:", round(return_percentage, 2), "%")
volatility = statistics.stdev(returns)
print("\n\n===== OVERALL PORTFOLIO =====")
print("\nPortfolio Return:", round(portfolio_return, 2), "%")
print("Portfolio Volatility:", round(volatility, 2), "%")

if volatility<=10:
    risk_level="Low"
elif volatility <= 20:
    risk_level = "Moderate"
else:
    risk_level="High"

sharpe_ratio = (portfolio_return - risk_free_rate) / volatility
print("Overall Risk:", risk_level)
print("Sharpe Ratio:", round(sharpe_ratio, 2))


