"""
Server Manager - Handles development and production server execution.

This module manages the different server execution modes including
auto-reload for development and production server startup.
"""

from src.logger_config import get_logger

logger = get_logger("server-manager")


def run_development_server(host: str, port: int):
    """
    Run server in development mode.

    Args:
        host (str): Server host
        port (int): Server port
    """
    logger.info("Starting development server")
    logger.info(f"🌐 Server will be available at http://{host}:{port}")
    logger.info("Press CTRL+C to stop")

    # Import the MCP server
    from main import mcp

    try:
        # Run the server with FastMCP's built-in method
        mcp.run(transport="sse")
    except KeyboardInterrupt:
        logger.info("Received keyboard interrupt, shutting down gracefully...")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise
    finally:
        logger.info("Server shutdown complete")


def run_production_server(host: str, port: int, server_name: str, log_level: str):
    """
    Run server in production mode.

    Args:
        host (str): Server host
        port (int): Server port
        server_name (str): Server name
        log_level (str): Log level
    """
    logger.info(f"🚀 Running MCP server with SSE transport on {host}:{port}")
    logger.info(f"📝 Server name: {server_name}")
    logger.info(f"📊 Log level: {log_level}")
    logger.info("Available tools:")
    logger.info("  - datetime_tool: Get current datetime")
    logger.info("  - timestamp_tool: Get current timestamp")
    logger.info("  - calculator_tool: Calculate arithmetic expressions")
    logger.info("  - operation_tool: Perform operations on two numbers")
    logger.info("  - operations_list_tool: List supported operations")
    logger.info("Press CTRL+C to stop the server")

    # Import the MCP server
    from main import mcp

    try:
        # Run the server with FastMCP's built-in method
        mcp.run(transport="sse")
    except KeyboardInterrupt:
        logger.info("Received keyboard interrupt, shutting down gracefully...")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise
    finally:
        logger.info("Server shutdown complete")
