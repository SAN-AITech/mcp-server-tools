"""
Calculator Tool - MCP interface for calculator operations.

This module provides MCP tool functions for calculator operations.
It acts as the interface layer between MCP protocol and business logic.
"""

from src.logger_config import get_logger
from src.services.calculator_service import CalculatorService

logger = get_logger("calculator-tool")


def calculate(expression: str) -> str:
    """
    Calculate arithmetic expressions.

    Args:
        expression (str): Mathematical expression to evaluate

    Returns:
        str: Result of the calculation or error message
    """
    logger.info(f"Executing calculate tool with expression: {expression}")

    service = CalculatorService()

    try:
        result = service.evaluate_expression(expression)
        return str(result)
    except ValueError as e:
        logger.error(f"Invalid expression '{expression}': {str(e)}")
        return f"Error: Invalid expression '{expression}' - {str(e)}"
    except ZeroDivisionError:
        logger.error(f"Division by zero in expression: {expression}")
        return f"Error: Division by zero in expression '{expression}'"
    except SyntaxError as e:
        logger.error(f"Syntax error in expression '{expression}': {str(e)}")
        return f"Error: Syntax error in expression '{expression}' - {str(e)}"

    return f"Error: Could not evaluate expression '{expression}'"


def calculate_operation(a: float, b: float, operation: str) -> str:
    """
    Perform mathematical operation on two numbers.

    Args:
        a (float): First number
        b (float): Second number
        operation (str): Operation to perform

    Returns:
        str: Result of the operation or error message
    """
    logger.info(f"Executing calculate_operation tool: {a} {operation} {b}")

    service = CalculatorService()

    try:
        result = service.perform_operation(a, b, operation)
        return str(result)
    except ValueError as e:
        logger.error(f"Invalid operation '{operation}': {str(e)}")
        return f"Error: Invalid operation '{operation}' - {str(e)}"
    except ZeroDivisionError:
        logger.error(f"Division by zero: {a} {operation} {b}")
        return f"Error: Division by zero - {a} {operation} {b}"

    return f"Error: Could not perform operation {a} {operation} {b}"


def get_supported_operations() -> str:
    """
    Get list of supported mathematical operations.

    Returns:
        str: List of supported operations
    """
    logger.info("Executing get_supported_operations tool")

    service = CalculatorService()

    try:
        operations = service.get_supported_operations()
        operations_list = ", ".join(
            [f"{op} ({desc})" for op, desc in operations.items()]
        )
        return f"Supported operations: {operations_list}"
    except RuntimeError as e:
        logger.error(f"Error getting supported operations: {str(e)}")
        return f"Error: Could not get supported operations - {str(e)}"

    return "Error: Could not get supported operations"
