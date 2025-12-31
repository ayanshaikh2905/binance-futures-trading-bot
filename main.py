import os
import sys
from dotenv import load_dotenv
from colorama import init, Fore, Style
from src.bot import BasicBot
from src.utils import validate_positive_float, validate_symbol

# Initialize colorama
init(autoreset=True)

def print_header():
    print(Fore.CYAN + Style.BRIGHT + "="*50)
    print(Fore.CYAN + Style.BRIGHT + "   BINANCE FUTURES TRADING BOT (USDT-M Testnet)   ")
    print(Fore.CYAN + Style.BRIGHT + "="*50)

def get_env_variable(var_name):
    val = os.getenv(var_name)
    if not val:
        print(Fore.RED + f"Error: {var_name} not found in .env file.")
        sys.exit(1)
    return val

def main():
    load_dotenv()
    print_header()

    api_key = get_env_variable("BINANCE_API_KEY")
    api_secret = get_env_variable("BINANCE_API_SECRET")

    print(Fore.YELLOW + "Connecting to Binance Testnet...")
    try:
        bot = BasicBot(api_key, api_secret, testnet=True)
        # Verify connection by getting account info
        info = bot.get_account_info()
        if not info:
             print(Fore.RED + "Failed to connect to account. Please check your credentials.")
             return
    except Exception as e:
        print(Fore.RED + f"Critical Error: {e}")
        return

    while True:
        print("\n" + Fore.GREEN + "MENU:")
        print("1. Place Order")
        print("2. View Open Orders")
        print("3. View Account Info")
        print("4. Exit")
        
        choice = input(Fore.WHITE + "\nEnter choice (1-4): ").strip()

        if choice == '1':
            place_order_menu(bot)
        elif choice == '2':
            view_orders_menu(bot)
        elif choice == '3':
            bot.get_account_info() # Logs logic handles printing
            print(Fore.BLUE + "Check logs for detailed info.")
        elif choice == '4':
            print(Fore.CYAN + "Exiting. Good luck!")
            break
        else:
            print(Fore.RED + "Invalid choice. Please try again.")

def place_order_menu(bot):
    print(Fore.YELLOW + "\n--- Place New Order ---")
    try:
        symbol = validate_symbol(input("Symbol (e.g., BTCUSDT): "))
        side = input("Side (BUY/SELL): ").upper()
        if side not in ['BUY', 'SELL']:
            print(Fore.RED + "Invalid side.")
            return

        order_type = input("Type (MARKET/LIMIT/STOP_MARKET/STOP): ").upper()
        if order_type not in ['MARKET', 'LIMIT', 'STOP_MARKET', 'STOP']:
            print(Fore.RED + "Invalid order type.")
            return

        qty_str = input("Quantity: ")
        quantity = validate_positive_float(qty_str)

        price = None
        if order_type in ['LIMIT', 'STOP']:
            price_str = input("Price: ")
            price = validate_positive_float(price_str)
            
        stop_price = None
        if order_type in ['STOP_MARKET', 'STOP']:
             stop_price_str = input("Stop Price: ")
             stop_price = validate_positive_float(stop_price_str)

        print(Fore.CYAN + "Sending order...")
        result = bot.place_order(symbol, side, order_type, quantity, price, stop_price)
        
        if result and "error" not in result:
            print(Fore.GREEN + f"Order Success! ID: {result.get('orderId')}, Status: {result.get('status')}")
        elif result and "error" in result:
            print(Fore.RED + f"Order Failed: {result['error']}")
        else:
            print(Fore.RED + "Order Failed. Check logs.")

    except ValueError as e:
        print(Fore.RED + f"Input Error: {e}")
    except Exception as e:
         print(Fore.RED + f"Unexpected Error: {e}")

def view_orders_menu(bot):
    symbol = input("Symbol (Optional, press Enter to skip): ").strip().upper()
    if not symbol:
        symbol = None
    
    orders = bot.get_open_orders(symbol)
    if orders:
        print(Fore.CYAN + f"\nFound {len(orders)} open orders:")
        for o in orders:
            print(f"- {o['symbol']} {o['side']} {o['type']} Qty:{o['origQty']} Price:{o['price']} ID:{o['orderId']}")
    else:
        print(Fore.YELLOW + "No open orders found.")

if __name__ == "__main__":
    main()
