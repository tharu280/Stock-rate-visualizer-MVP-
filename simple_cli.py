import yfinance as yf
import pandas as pd

# --- THE MEMORY (A Simple Dictionary) ---
# Instead of a database, we use a global dictionary.
# Structure: { "JKH": 100, "DIAL": 500 }
portfolio = {}

# --- FUNCTIONS ---


def add_stock():
    print("\n--- ADD STOCK ---")
    symbol = input("Enter Stock Symbol (e.g. JKH): ").upper()

    # 1. Input Validation (Ensure it's a number)
    try:
        qty = float(input(f"How many shares of {symbol} do you own? "))
    except ValueError:
        print("❌ Error: Quantity must be a number.")
        return  # Stop the function here if error

    # 2. Save to our dictionary (The "Session Memory")
    if symbol in portfolio:
        portfolio[symbol] += qty  # If exists, add to existing count
    else:
        portfolio[symbol] = qty  # If new, create entry

    print(f"✅ Added! You now have {portfolio[symbol]} shares of {symbol}.")


def view_portfolio():
    print("\n... Connecting to Market ...")

    if not portfolio:
        print("⚠️ Your portfolio is empty. Add stocks first!")
        return

    results = []
    total_value = 0

    # 3. Loop through our dictionary
    for symbol, qty in portfolio.items():

        # Handle Sri Lanka Suffix for Yahoo
        search_ticker = symbol
        if not symbol.endswith(".CM"):
            search_ticker = f"{symbol}.CM"

        try:
            # Fetch Live Data
            stock = yf.Ticker(search_ticker)
            price = stock.fast_info['last_price']

            # Fallback if fast_info fails (sometimes happens with CSE)
            if price is None:
                hist = stock.history(period="1d")
                price = hist['Close'].iloc[-1]

            # Calculate Value
            value = price * qty
            total_value += value

            # Add to list for the table
            results.append({
                "Stock": symbol,
                "Qty": qty,
                "Price (LKR)": round(price, 2),
                "Value (LKR)": round(value, 2)
            })

        except Exception as e:
            print(f"❌ Error fetching {symbol}: {e}")

    # 4. Display the Table
    if results:
        print("\n" + "="*35)
        print("  🇱🇰 CURRENT PORTFOLIO STATUS")
        print("="*35)

        # Convert list to Pandas DataFrame for a pretty print
        df = pd.DataFrame(results)
        print(df.to_string(index=False))

        print("-" * 35)
        print(f"💰 TOTAL NET WORTH: LKR {total_value:,.2f}")
        print("-" * 35 + "\n")

# --- MAIN LOOP ---


def main():
    while True:
        print("\n=== STOCK TRACKER MENU ===")
        print("1. Add Stock")
        print("2. Check Portfolio Value")
        print("3. Quit")

        choice = input("Choose (1-3): ")

        if choice == '1':
            add_stock()
        elif choice == '2':
            view_portfolio()
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
