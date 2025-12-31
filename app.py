import streamlit as st
import os
import pandas as pd
from dotenv import load_dotenv
from src.bot import BasicBot
from src.utils import validate_positive_float, validate_symbol
import logging

# Load environment variables
load_dotenv()

# Initialize Bot
@st.cache_resource
def get_bot():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    if not api_key or not api_secret:
        st.error("API keys not found in .env file.")
        return None
    try:
        return BasicBot(api_key, api_secret, testnet=True)
    except Exception as e:
        st.error(f"Failed to initialize bot: {e}")
        return None

bot = get_bot()

# Set page config
st.set_page_config(page_title="Binance Futures Bot", page_icon="📈", layout="wide")

# Header
st.title("📈 Binance Futures Trading Bot (Testnet)")
st.markdown("---")

if bot:
    # Sidebar - Account Info
    st.sidebar.header("Account Info")
    if st.sidebar.button("Refresh Account Info"):
        info = bot.get_account_info()
        if info:
            st.sidebar.success(f"Balance: {info.get('totalWalletBalance')} USDT")
            st.sidebar.json(info)
        else:
             st.sidebar.error("Could not fetch account info.")

    # Main Layout
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Place Order")
        with st.form("order_form"):
            symbol = st.text_input("Symbol", value="BTCUSDT").upper()
            side = st.selectbox("Side", ["BUY", "SELL"])
            order_type = st.selectbox("Order Type", ["MARKET", "LIMIT", "STOP_MARKET", "STOP"])
            quantity = st.text_input("Quantity", value="0.001")
            
            price = st.text_input("Price (for LIMIT/STOP)", value="")
            stop_price = st.text_input("Stop Price (for STOP/STOP_MARKET)", value="")

            submit = st.form_submit_button("Place Order")

            if submit:
                try:
                    qty = validate_positive_float(quantity)
                    
                    p = None
                    if order_type in ['LIMIT', 'STOP']:
                        p = validate_positive_float(price)
                    
                    sp = None
                    if order_type in ['STOP_MARKET', 'STOP']:
                        sp = validate_positive_float(stop_price)

                    result = bot.place_order(symbol, side, order_type, qty, p, sp)
                    if result and "error" not in result:
                        st.success(f"Order Placed! ID: {result.get('orderId')}, Status: {result.get('status')}")
                    elif result and "error" in result:
                        st.error(f"{result['error']}")
                    else:
                        st.error("Order Failed. Check logs.")

                except ValueError as e:
                    st.error(f"Input Error: {e}")
                except Exception as e:
                    st.error(f"Unexpected Error: {e}")

    with col2:
        st.subheader("Open Orders")
        if st.button("Refresh Open Orders"):
            orders = bot.get_open_orders(symbol if symbol else None)
            if orders:
                df = pd.DataFrame(orders)
                # Select relevant columns if they exist
                cols = ['symbol', 'side', 'type', 'origQty', 'price', 'stopPrice', 'status', 'orderId']
                existing_cols = [c for c in cols if c in df.columns]
                st.dataframe(df[existing_cols])
            else:
                st.info("No open orders found.")
    
    st.markdown("---")
    st.subheader("Bot Logs (Last 50 lines)")
    try:
        if os.path.exists("bot.log"):
            with open("bot.log", "r") as f:
                lines = f.readlines()
                st.code("".join(lines[-50:]))
        else:
            st.warning("No log file found yet.")
    except Exception as e:
        st.error(f"Could not read logs: {e}")

else:
    st.warning("Bot initialization failed. Please check your .env file and credentials.")
