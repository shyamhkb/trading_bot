from binance.client import Client
from binance.exceptions import BinanceAPIException
import logging

# ------------------ Logging Setup ------------------
logging.basicConfig(
    filename="bot_logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ------------------ Bot Class -----------------------
class TradingBot:
    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret, testnet=True)
        print("\n✅ Bot connected to Binance Futures Testnet!")

    # -------- Market Order --------
    def market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type="MARKET",
                quantity=quantity
            )
            print("\n✔ Market Order Placed Successfully!")
            print(order)
            logging.info(f"Market Order: {order}")
        except BinanceAPIException as e:
            print("\n❌ Error placing market order:", e)
            logging.error(e)

    # -------- Limit Order --------
    def limit_order(self, symbol, side, quantity, price):
        try:
            price = float(price) # convert price to float
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type="LIMIT",
                timeInForce="GTC",
                price=price,
                quantity=quantity
            )
            print("\n✔ Limit Order Placed Successfully!")
            print(order)
            logging.info(f"Limit Order: {order}")
        except BinanceAPIException as e:
            print("\n❌ Error placing limit order:", e)
            logging.error(e)

    # -------- Stop-Limit Order --------
    def stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type="STOP",
                stopPrice=stop_price,
                price=limit_price,
                timeInForce="GTC",
                quantity=quantity
            )
            print("\n✔ Stop-Limit Order Placed Successfully!")
            print(order)
            logging.info(f"Stop-Limit Order: {order}")
        except BinanceAPIException as e:
            print("\n❌ Error placing stop-limit order:", e)
            logging.error(e)

    # -------- Check Balance --------
    def check_balance(self):
        try:
            balance = self.client.futures_account_balance()
            print("\n💰 Account Balance:")
            for item in balance:
                print(item)
            logging.info(f"Balance: {balance}")
        except BinanceAPIException as e:
            print("\n❌ Error getting balance:", e)
            logging.error(e)


# ------------------ Main Menu -----------------------
def main():
    print("\n====== BINANCE FUTURES TESTNET TRADING BOT ======\n")

    api_key = input("Enter your API Key: ")
    api_secret = input("Enter your API Secret: ")

    bot = TradingBot(api_key, api_secret)

    while True:
        print("""
============= MENU =============
1. Place Market Order
2. Place Limit Order
3. Place Stop-Limit Order
4. Check Account Balance
5. Exit
================================
""")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            symbol = input("Enter symbol (e.g., BTCUSDT): ")
            side = input("BUY or SELL: ")
            qty = float(input("Quantity: "))
            bot.market_order(symbol, side, qty)

        elif choice == "2":
            symbol = input("Enter symbol (e.g., BTCUSDT): ")
            side = input("BUY or SELL: ")
            qty = float(input("Quantity: "))
            price = input("Limit Price: ")
            bot.limit_order(symbol, side, qty, price)

        elif choice == "3":
            symbol = input("Enter symbol (e.g., BTCUSDT): ")
            side = input("BUY or SELL: ")
            qty = float(input("Quantity: "))
            stop_price = input("Stop Price: ")
            limit_price = input("Limit Price: ")
            bot.stop_limit_order(symbol, side, qty, stop_price, limit_price)

        elif choice == "4":
            bot.check_balance()

        elif choice == "5":
            print("\n👋 Exiting bot…")
            break

        else:
            print("\n❌ Invalid choice, try again.")


if __name__ == "__main__":
    main()