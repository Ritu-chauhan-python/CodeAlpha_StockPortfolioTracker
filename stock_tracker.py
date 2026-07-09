# ---------------------------------------------
# CodeAlpha Internship
# Task 2 - Stock Portfolio Tracker
# Developed by: Ritu
# ---------------------------------------------

# Dictionary of available stocks and their prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 300
}

# Display available stocks
print("====== Available Stocks ======")

for stock in stocks:
    print(stock, "= ₹", stocks[stock])

# Take input from the user
stock_name = input("\nEnter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))

# Check if the stock exists
if stock_name in stocks:
    total = stocks[stock_name] * quantity

    print("\n====== Portfolio Summary ======")
    print("Stock Name      :", stock_name)
    print("Stock Price     : ₹", stocks[stock_name])
    print("Quantity        :", quantity)
    print("Total Investment: ₹", total)

    # Save result in a text file
    file = open("portfolio.txt", "w", encoding="utf-8")

    file.write("====== Portfolio Summary ======\n")
    file.write(f"Stock Name      : {stock_name}\n")
    file.write(f"Stock Price     : ₹ {stocks[stock_name]}\n")
    file.write(f"Quantity        : {quantity}\n")
    file.write(f"Total Investment: ₹ {total}\n")

    file.close()

    print("\nPortfolio details have been saved in portfolio.txt")

else:
    print("\nSorry! Stock not found.")