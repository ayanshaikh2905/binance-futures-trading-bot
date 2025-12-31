from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from src.utils import setup_logger

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.logger = setup_logger("BasicBot")
        self.logger.info("Initializing BasicBot...")
        
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            self.logger.info(f"Binance Client initialized (Testnet: {testnet})")
        except Exception as e:
            self.logger.error(f"Failed to initialize Binance Client: {e}")
            raise

    def get_account_info(self):
        """Fetch and log account balance details."""
        try:
            info = self.client.futures_account()
            # Log some key details
            total_wallet_balance = info.get('totalWalletBalance', '0.0')
            self.logger.info(f"Connected. Total Wallet Balance: {total_wallet_balance} USDT")
            return info
        except BinanceAPIException as e:
            self.logger.error(f"API Error fetching account info: {e}")
        except BinanceRequestException as e:
            self.logger.error(f"Network Error fetching account info: {e}")
        except Exception as e:
            self.logger.error(f"Unexpected error fetching account info: {e}")
        return None

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        """
        Places a futures order.
        
        :param symbol: Trading symbol, e.g., 'BTCUSDT'
        :param side: 'BUY' or 'SELL'
        :param order_type: 'MARKET', 'LIMIT', 'STOP_MARKET', etc.
        :param quantity: Order quantity
        :param price: Order price (required for LIMIT)
        :param stop_price: Trigger price (required for STOP_MARKET)
        """
        self.logger.info(f"Attempting to place {side} {order_type} order for {quantity} {symbol}...")
        
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
        }

        if order_type == 'LIMIT':
            if not price:
                self.logger.error("Price is required for LIMIT orders.")
                return None
            params['price'] = price
            params['timeInForce'] = 'GTC'  # Good Till Cancelled is standard for Limit
        
        if order_type == 'STOP_MARKET':
             if not stop_price:
                 self.logger.error("Stop Price is required for STOP_MARKET orders.")
                 return None
             params['stopPrice'] = stop_price

        if order_type == 'STOP': # Stop Limit
            if not price or not stop_price:
                self.logger.error("Both Price and Stop Price are required for STOP (Stop-Limit) orders.")
                return None
            params['price'] = price
            params['stopPrice'] = stop_price
            params['timeInForce'] = 'GTC'

        try:
            order = self.client.futures_create_order(**params)
            self.logger.info(f"Order placed successfully! ID: {order['orderId']}, Status: {order['status']}")
            return order
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error placing order: {e.message} (Code: {e.code})")
            return {"error": f"Binance API Error: {e.message}"}
        except BinanceRequestException as e:
            self.logger.error(f"Network Request Error placing order: {e}")
            return {"error": f"Network Error: {e}"}
        except Exception as e:
            self.logger.error(f"Unexpected error placing order: {e}")
            return {"error": f"Unexpected Error: {e}"}

    def get_open_orders(self, symbol=None):
        """Fetches open orders."""
        try:
            orders = self.client.futures_get_open_orders(symbol=symbol)
            self.logger.info(f"Retrieved {len(orders)} open orders.")
            return orders
        except Exception as e:
            self.logger.error(f"Error fetching open orders: {e}")
            return []
