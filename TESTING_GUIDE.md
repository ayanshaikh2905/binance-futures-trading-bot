# Binance Futures Trading Bot - Testing Guide

This guide will help you verify the bot's functionality using the **Streamlit Web Interface**.

## 1. Prerequisites
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## 2. Launch the App
Run the Streamlit app:
```bash
streamlit run app.py
```
*Your browser should automatically open `http://localhost:8501`*

## 3. Test Cases

### Test A: Connection & Account Info
1. Look at the **Sidebar** on the left.
2. Click **Refresh Account Info**.
3. **Success Criteria**: A green box appears with your "Balance: ... USDT" and the JSON response is displayed below.

### Test B: Place a STOP-LIMIT Order
1. **Check Current Price**: Look at the "Open Orders" or "Account Info" (or check an external ticker). Let's assume BTC is at **$95,000**.
2. Go to the **Place Order** section.
3. **Symbol**: `BTCUSDT`
4. **Side**: `BUY`
5. **Order Type**: `STOP`
6. **Quantity**: `0.003`
7. **Price**: `96000` (Limit Price to buy at).
8. **Stop Price**: `95500` (Trigger Price - MUST be **HIGHER** than current market price for a BUY STOP).
   > **Note**: If you get "Order would immediately trigger", your Stop Price is too low.
9. Click **Place Order**.
10. **Success Criteria**: A green "Order Placed!" success message appears.

### Test C: Verify in Open Orders
1. Go to the **Open Orders** section (Right Column).
2. Click **Refresh Open Orders**.
3. **Success Criteria**: You should see a table listing your open orders. Verify that:
   - The new order is listed.
   - `type` is `STOP`.
   - `price` and `stopPrice` match what you entered.

### Test D: Place a MARKET Order
1. **Symbol**: `BTCUSDT`
2. **Side**: `SELL`
3. **Order Type**: `MARKET`
4. **Quantity**: `0.003` (Ensure value > 100 USDT)
5. Click **Place Order**.
6. **Success Criteria**: A green "Order Placed!" message appears.

### Test E: Check Logs
1. Scroll down to the **Bot Logs** section at the bottom of the page.
2. **Success Criteria**: You should see recent log entries corresponding to your actions (e.g., "Attempting to place BUY STOP order...", "Order placed successfully!").

---

## Troubleshooting
- **"Command not found"**: Ensure you are in the correct directory `d:\Me\Projects\binance-futures-trading-bot`.
- **API Errors**: Check your `.env` file and ensure your API Key and Secret are correct and have Futures Trading permissions on the Testnet.
