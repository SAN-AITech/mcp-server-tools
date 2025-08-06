"""
DateTime Tool - MCP interface for datetime operations.

This module provides MCP tool functions for datetime operations.
It acts as the interface layer between MCP protocol and business logic.
"""

from src.logger_config import get_logger
from src.services.datetime_service import DateTimeService

logger = get_logger("datetime-tool")


def get_datetime(format: str = "iso") -> str:
    """
    Get current datetime in the specified format.

    Args:
        format (str): Output format ("iso" or "formatted")

    Returns:
        str: Formatted datetime string or error message
    """
    logger.info(f"Executing get_datetime tool with format: {format}")

    service = DateTimeService()

    try:
        return service.get_current_datetime(format)
    except ValueError as e:
        logger.error(f"Invalid format '{format}': {str(e)}")
        return f"Error: Invalid format '{format}'. Use 'iso' or 'formatted'."

    return f"Error: Could not get datetime with format '{format}'"


def get_timestamp() -> str:
    """
    Get current timestamp.

    Returns:
        str: Current timestamp as string
    """
    logger.info("Executing get_timestamp tool")

    service = DateTimeService()

    try:
        timestamp = service.get_timestamp()
        return str(timestamp)
    except OSError as e:
        logger.error(f"OS error getting timestamp: {str(e)}")
        return f"Error: Could not get timestamp - {str(e)}"
    except RuntimeError as e:
        logger.error(f"Runtime error getting timestamp: {str(e)}")
        return f"Error: Could not get timestamp - {str(e)}"

    return "Error: Could not get timestamp"
