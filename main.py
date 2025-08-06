"""
MCP Server Tools - Simple Model Context Protocol Server

This module implements a simple MCP server using FastMCP that provides
datetime and calculator tools. The server supports both stdio (development)
and SSE (production) transport protocols.

Architecture:
- Presentation Layer: main.py (MCP server setup)
- Tools Layer: src/tools/ (MCP interface)
- Services Layer: src/services/ (Core business logic)
- Server Management: src/server_manager.py (Development/Production execution)

Usage:
    Development (stdio): uv run mcp dev main.py
    Production (SSE):   uv run python main.py
    Development (Docker): docker-compose --profile dev up
    Production (Docker): docker-compose --profile prod up

Author: [Your Name]
Version: 0.1.0
"""

import os
import sys

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

from src.logger_config import get_logger, suppress_stdio_logging
from src.server_manager import run_development_server, run_production_server
from src.tools.calculator_tool import (
    calculate,
    calculate_operation,
    get_supported_operations,
)
from src.tools.datetime_tool import get_datetime, get_timestamp

# Load environment variables from .env file
load_dotenv()

# Suppress logging in stdio mode to avoid protocol interference
suppress_stdio_logging()

# Get logger
logger = get_logger("main")


# Smart host configuration based on execution mode
def get_host():
    """Get appropriate host based on execution mode."""
    # Debug: Print sys.argv to understand the structure
    logger.debug(f"sys.argv: {sys.argv}")

    # Check if we're running with mcp dev (stdio mode)
    # When running "uv run mcp dev main.py", the structure is:
    # sys.argv = ['/path/to/venv/bin/mcp', 'dev', 'main.py']
    is_mcp_dev = len(sys.argv) > 1 and sys.argv[1] == "dev"

    logger.debug(f"is_mcp_dev: {is_mcp_dev}")

    if is_mcp_dev:
        # For mcp dev (stdio), ALWAYS use localhost regardless of .env
        logger.info("Detected mcp dev mode, using localhost (ignoring .env HOST)")
        # Explicitly set the environment variable to override .env
        os.environ["HOST"] = "localhost"
        return "localhost"
    else:
        # For SSE/Docker, use 0.0.0.0 from .env or default
        logger.info("Detected SSE/Docker mode, using 0.0.0.0")
        return os.getenv("HOST", "0.0.0.0")


# Server configuration from environment variables
HOST = get_host()
PORT = int(os.getenv("PORT", "8050"))
DEV_MODE = os.getenv("DEV_MODE", "false").lower() == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
SERVER_NAME = os.getenv("SERVER_NAME", "mcp-server-tools")

logger.info("Initializing MCP server with configuration:")
logger.info(f"  Host: {HOST}")
logger.info(f"  Port: {PORT}")
logger.info(f"  Development Mode: {DEV_MODE}")
logger.info(f"  Log Level: {LOG_LEVEL}")
logger.info(f"  Server Name: {SERVER_NAME}")

# Create an MCP server instance
# FastMCP handles both stdio and SSE transport automatically
mcp = FastMCP(
    name=SERVER_NAME,
    host=HOST,
    port=PORT,
)

logger.info("MCP server instance created successfully")


# Register tools with MCP server
# These are the presentation layer functions that interface with MCP protocol
@mcp.tool()
def datetime_tool(format: str = "iso") -> str:
    """
    Get current datetime information.

    This tool returns the current date and time in various formats.
    Uses DateTimeService for business logic and handles MCP protocol.

    Args:
        format (str): Output format for the datetime
            - "iso": ISO 8601 format (e.g., "2025-01-08T22:30:00.123456")
            - "formatted": Human-readable format (e.g., "2025-01-08 22:30:00")
            Default: "iso"

    Returns:
        str: Current datetime in the specified format or error message
    """
    logger.info(f"Executing datetime_tool MCP function with format: {format}")
    return get_datetime(format)


@mcp.tool()
def timestamp_tool() -> str:
    """
    Get current timestamp.

    Returns:
        str: Current timestamp as string
    """
    logger.info("Executing timestamp_tool MCP function")
    return get_timestamp()


@mcp.tool()
def calculator_tool(expression: str) -> str:
    """
    Calculate arithmetic expressions.

    This tool evaluates mathematical expressions and returns the result.
    Uses CalculatorService for business logic and handles MCP protocol.

    Args:
        expression (str): Mathematical expression to evaluate
            Examples: "2 + 3", "10 * 5", "100 / 4", "2 ** 8"

    Returns:
        str: Result of the calculation or error message
    """
    logger.info(f"Executing calculator_tool MCP function with expression: {expression}")
    return calculate(expression)


@mcp.tool()
def operation_tool(a: float, b: float, operation: str) -> str:
    """
    Perform mathematical operation on two numbers.

    Args:
        a (float): First number
        b (float): Second number
        operation (str): Operation to perform ("+", "-", "*", "/", "**", "%")

    Returns:
        str: Result of the operation or error message
    """
    logger.info(f"Executing operation_tool MCP function: {a} {operation} {b}")
    return calculate_operation(a, b, operation)


@mcp.tool()
def operations_list_tool() -> str:
    """
    Get list of supported mathematical operations.

    Returns:
        str: List of supported operations
    """
    logger.info("Executing operations_list_tool MCP function")
    return get_supported_operations()


# Main execution block
if __name__ == "__main__":
    """
    Main entry point for the MCP server.

    This block runs when the script is executed directly (not imported).
    It starts the server with SSE transport for production use.

    The server will:
    1. Print startup information
    2. Start listening on the configured HOST:PORT
    3. Handle incoming MCP requests
    4. Log server activity
    """

    logger.info("Starting MCP server application")

    # Check for development mode
    if "--dev" in sys.argv or DEV_MODE:
        logger.info("Development mode detected")
        run_development_server(HOST, PORT)
    else:
        logger.info("Production mode detected")
        run_production_server(HOST, PORT, SERVER_NAME, LOG_LEVEL)
