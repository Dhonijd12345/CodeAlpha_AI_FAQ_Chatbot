"""
Logging module for the AI & Machine Learning FAQ Chatbot.
Configures file and stream logging for the application.
"""

import logging
import sys
from config import LOG_FILE


def setup_logger(name: str = "chatbot", level: int = logging.INFO) -> logging.Logger:
    """
    Sets up a logger with handlers for both stdout stream and file.

    Args:
        name (str): The name of the logger.
        level (int): Logging level (e.g. logging.INFO).

    Returns:
        logging.Logger: The configured Logger instance.
    """
    logger = logging.getLogger(name)

    # If the logger has handlers already, don't add duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(level)

    # Create formatter
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
    )

    # Console Handler (Stdout)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    console_handler.setLevel(level)
    logger.addHandler(console_handler)

    # File Handler
    try:
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setFormatter(formatter)
        file_handler.setLevel(level)
        logger.addHandler(file_handler)
    except Exception as e:
        print(f"Warning: Could not set up file logger handler. Exception: {e}", file=sys.stderr)

    return logger


# Initialize root-level logger for use across files
logger = setup_logger("app_root")
logger.info("Logging module initialized successfully.")
