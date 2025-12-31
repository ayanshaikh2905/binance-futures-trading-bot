# Binance Futures Trading Bot (Testnet)

A production-quality Python trading bot for the Binance Futures Testnet (USDT-M), featuring a CLI interface, **Streamlit Web UI**, robust logging, and support for Market, Limit, Stop-Market, and **Stop-Limit** orders.

## Features
- **Web Interface (New)**: User-friendly dashboard built with Streamlit.
- **Interactive CLI**: Easy-to-use terminal menu system.
- **Order Types**: Market, Limit, Stop-Market, Stop-Limit.
- **Safety**: Inputs are validated (positive numbers, symbol formats).
- **Logging**: Comprehensive logs saved to `bot.log` and printed to console (visible in UI).
- **Structure**: Clean separation involving `main.py`, `app.py`, `src/bot.py`, and `src/utils.py`.

## Setup

1.  **Install Python 3.8+**
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Environment Variables**:
    - Copy `.env.example` to `.env`
    - Add your Testnet API Key and Secret from [Binance Futures Testnet](https://testnet.binancefuture.com).

## Usage

### Option 1: Web Interface (Recommended)
Run the Streamlit app:
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

### Option 2: Command Line Interface
Run the bot:
```bash
python main.py
```
Follow the on-screen menu to place orders or view account status.

## Project Structure
- `app.py`: Streamlit web application.
- `main.py`: CLI entry point.
- `src/bot.py`: `BasicBot` class handling Binance API interactions.
- `src/utils.py`: Logging configuration and input validation.
- `TESTING_GUIDE.md`: Step-by-step guide to verify features.
