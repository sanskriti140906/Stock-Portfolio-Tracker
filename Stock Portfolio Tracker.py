def stock_portfolio_tracker():
    # 1. Hardcoded dictionary defining stock prices (as requested)
    stock_prices = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "GOOG": 150.0,
        "AMZN": 175.0,
        "MSFT": 420.0
    }
    
    print("Welcome to the Stock Portfolio Tracker!")
    print("---------------------------------------")
    print("Available stocks in our system:")
    # Display the available stocks neatly to the user
    for symbol, price in stock_prices.items():
        print(f"- {symbol}: ${price}")
    print("---------------------------------------")
    
    # 2. Get user input for stock name
    # .upper() converts input to uppercase to match the dictionary keys (e.g., 'aapl' -> 'AAPL')
    stock_name = input("Enter the stock symbol you want to buy/track: ").upper().strip()
    
    # Check if the entered stock exists in our dictionary
    if stock_name in stock_prices:
        try:
            # 3. Get user input for quantity and convert to an integer
            quantity = int(input(f"Enter the quantity of shares for {stock_name}: "))
            
            if quantity <= 0:
                print("Quantity must be a positive number.")
                return
                
            # 4. Perform the basic arithmetic calculation
            price_per_share = stock_prices[stock_name]
            total_investment = quantity * price_per_share
            
            # Display the result to the user
            print("\n============= PORTFOLIO SUMMARY =============")
            print(f"Stock:        {stock_name}")
            print(f"Shares Owned: {quantity}")
            print(f"Price/Share:  ${price_per_share:.2f}")
            print(f"Total Value:  ${total_investment:.2f}")
            print("=============================================")
            
            # 5. Optional: Save the result to a .txt file (Bonus Criteria!)
            save_choice = input("\nDo you want to save this summary to a file? (yes/no): ").lower().strip()
            if save_choice == 'yes':
                with open("portfolio_summary.txt", "w") as file:
                    file.write("============= PORTFOLIO SUMMARY =============\n")
                    file.write(f"Stock:        {stock_name}\n")
                    file.write(f"Shares Owned: {quantity}\n")
                    file.write(f"Price/Share:  ${price_per_share:.2f}\n")
                    file.write(f"Total Value:  ${total_investment:.2f}\n")
                    file.write("=============================================\n")
                print("Summary successfully saved to 'portfolio_summary.txt'!")
                
        except ValueError:
            print("Invalid input! Please enter a valid whole number for the quantity.")
            
    else:
        print(f"Error: '{stock_name}' is not in our tracking system. Please run the program again and choose from the list.")

# Run the program
if __name__ == "__main__":
    stock_portfolio_tracker()