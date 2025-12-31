import logging
import sys
import os

def setup_logger(name="trading_bot", log_file="bot.log", level=logging.INFO):
    """
    Sets up a logger that writes to both console and a file.
    """
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    handler_file = logging.FileHandler(log_file)
    handler_file.setFormatter(formatter)

    handler_console = logging.StreamHandler(sys.stdout)
    handler_console.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid adding handlers multiple times if logger is reused
    if not logger.handlers:
        logger.addHandler(handler_file)
        logger.addHandler(handler_console)

    return logger

def validate_positive_float(value_str):
    """
    Parses string to float and ensures it's positive.
    Returns float or raises ValueError.
    """
    try:
        val = float(value_str)
        if val <= 0:
            raise ValueError("Value must be positive")
        return val
    except ValueError:
        raise ValueError(f"Invalid number: {value_str}")

def validate_symbol(symbol):
    """
    Basic uppercase validation for symbol.
    """
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol cannot be empty")
    return symbol.upper()
