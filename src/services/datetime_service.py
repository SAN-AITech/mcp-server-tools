"""
DateTime Service - Core business logic for datetime operations.

This module provides pure business logic for datetime operations.
It is independent of MCP and can be used in any context.
"""

from datetime import datetime

from src.logger_config import get_logger

logger = get_logger("datetime-service")


class DateTimeService:
    """Service class for datetime operations."""

    def get_current_datetime(self, format_type: str = "iso") -> str:
        """
        Get current datetime in the specified format.

        Args:
            format_type (str): Output format ("iso" or "formatted")

        Returns:
            str: Formatted datetime string

        Raises:
            ValueError: If format_type is not supported
        """
        logger.info(f"Getting current datetime with format: {format_type}")

        now = datetime.now()
        logger.debug(f"Current datetime object: {now}")

        if format_type == "iso":
            return now.isoformat()
        elif format_type == "formatted":
            return now.strftime("%Y-%m-%d %H:%M:%S")
        else:
            error_msg = f"Unsupported format: {format_type}. Use 'iso' or 'formatted'."
            logger.error(error_msg)
            raise ValueError(error_msg)

    def get_timestamp(self) -> float:
        """
        Get current timestamp.

        Returns:
            float: Current timestamp
        """
        logger.info("Getting current timestamp")

        timestamp = datetime.now().timestamp()
        logger.debug(f"Current timestamp: {timestamp}")

        return timestamp

    def format_datetime(self, dt: datetime, format_type: str = "iso") -> str:
        """
        Format a datetime object.

        Args:
            dt (datetime): Datetime object to format
            format_type (str): Output format ("iso" or "formatted")

        Returns:
            str: Formatted datetime string

        Raises:
            ValueError: If format_type is not supported
        """
        logger.info(f"Formatting datetime with format: {format_type}")

        if format_type == "iso":
            return dt.isoformat()
        elif format_type == "formatted":
            return dt.strftime("%Y-%m-%d %H:%M:%S")
        else:
            error_msg = f"Unsupported format: {format_type}. Use 'iso' or 'formatted'."
            logger.error(error_msg)
            raise ValueError(error_msg)
