"""
Logger configuration for MCP Server Tools.

This module provides centralized logging configuration with proper output handling
for both stdio (development) and SSE (production) transport modes.
"""

import logging
import os
import sys


def is_stdio_mode() -> bool:
    """
    Check if we're running in stdio mode (mcp dev).

    Returns:
        bool: True if running in stdio mode, False otherwise
    """
    return len(sys.argv) > 1 and "mcp" in sys.argv[1] or not sys.stdout.isatty()


def suppress_stdio_logging():
    """
    Suppress all logging when running in stdio mode to avoid protocol interference.
    This includes FastMCP's internal logging.
    """
    if is_stdio_mode():
        # Completely disable all logging in stdio mode
        logging.disable(logging.CRITICAL)

        # Also set specific loggers to CRITICAL level
        logging.getLogger("mcp").setLevel(logging.CRITICAL)
        logging.getLogger("fastmcp").setLevel(logging.CRITICAL)
        logging.getLogger("uvicorn").setLevel(logging.CRITICAL)
        logging.getLogger("fastapi").setLevel(logging.CRITICAL)
        logging.getLogger("starlette").setLevel(logging.CRITICAL)


def setup_logger(
    name: str = "mcp-server-tools", level: str | None = None
) -> logging.Logger:
    """
    Setup and configure logger for the application.

    Args:
        name (str): Logger name
        level (Optional[str]): Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
                              If None, uses LOG_LEVEL from environment or defaults to INFO

    Returns:
        logging.Logger: Configured logger instance
    """
    # Get log level from environment or use default
    if level is None:
        level = os.getenv("LOG_LEVEL", "INFO").upper()

    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level))

    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger

    # Check if we're running in stdio mode (mcp dev)
    # When mcp dev runs our script, it communicates via stdin/stdout
    # We need to suppress logging to avoid protocol interference
    if is_stdio_mode():
        # In stdio mode, use a null handler to suppress all logging
        # This prevents interference with the MCP stdio protocol
        null_handler = logging.NullHandler()
        logger.addHandler(null_handler)
        return logger

    # For normal execution (SSE mode or development), use stderr for logging
    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setLevel(getattr(logging, level))

    # Create formatter
    formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    console_handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(console_handler)

    return logger


def get_logger(name: str = "mcp-server-tools") -> logging.Logger:
    """
    Get a configured logger instance.

    Args:
        name (str): Logger name

    Returns:
        logging.Logger: Configured logger instance
    """
    return setup_logger(name)


# Create default logger instance
logger = get_logger()
