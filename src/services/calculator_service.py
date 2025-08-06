"""
Calculator Service - Core business logic for mathematical operations.

This module provides pure business logic for mathematical operations.
It is independent of MCP and can be used in any context.
"""

import operator

from src.logger_config import get_logger

logger = get_logger("calculator-service")


class CalculatorService:
    """Service class for mathematical operations."""

    def evaluate_expression(self, expression: str) -> float:
        """
        Evaluate a mathematical expression safely.

        Args:
            expression (str): Mathematical expression to evaluate

        Returns:
            float: Result of the evaluation

        Raises:
            ValueError: If expression contains invalid characters
            ZeroDivisionError: If division by zero occurs
            SyntaxError: If expression has syntax errors
        """
        logger.info(f"Evaluating expression: {expression}")

        # Basic validation - only allow safe operations
        allowed_chars = set("0123456789+-*/.() ")
        if not all(c in allowed_chars for c in expression):
            error_msg = f"Invalid characters in expression: {expression}"
            logger.error(error_msg)
            raise ValueError(error_msg)

        try:
            # Use eval with restricted globals for safety
            result = eval(expression, {"__builtins__": {}}, {})

            if not isinstance(result, int | float):
                error_msg = f"Expression result is not a number: {result}"
                logger.error(error_msg)
                raise ValueError(error_msg)

            logger.debug(f"Expression evaluation result: {result}")
            return result
        except ZeroDivisionError:
            logger.error(f"Division by zero in expression: {expression}")
            raise
        except SyntaxError as e:
            logger.error(f"Syntax error in expression '{expression}': {str(e)}")
            raise
        except NameError as e:
            logger.error(f"Name error in expression '{expression}': {str(e)}")
            raise ValueError(f"Invalid expression: {expression}") from e
        except TypeError as e:
            logger.error(f"Type error in expression '{expression}': {str(e)}")
            raise ValueError(f"Invalid expression: {expression}") from e

    def perform_operation(self, a: float, b: float, operation: str) -> float:
        """
        Perform a mathematical operation on two numbers.

        Args:
            a (float): First number
            b (float): Second number
            operation (str): Operation to perform

        Returns:
            float: Result of the operation

        Raises:
            ValueError: If operation is not supported
            ZeroDivisionError: If division by zero occurs
        """
        logger.info(f"Performing operation: {a} {operation} {b}")

        operations = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
            "**": operator.pow,
            "%": operator.mod,
        }

        if operation not in operations:
            error_msg = f"Unsupported operation: {operation}"
            logger.error(error_msg)
            raise ValueError(error_msg)

        try:
            result = operations[operation](a, b)
            logger.debug(f"Operation result: {a} {operation} {b} = {result}")
            return result
        except ZeroDivisionError:
            logger.error(f"Division by zero: {a} {operation} {b}")
            raise

    def get_supported_operations(self) -> dict[str, str]:
        """
        Get list of supported mathematical operations.

        Returns:
            dict: Dictionary mapping operation symbols to descriptions
        """
        logger.info("Getting supported operations")

        operations = {
            "+": "Addition",
            "-": "Subtraction",
            "*": "Multiplication",
            "/": "Division",
            "**": "Exponentiation",
            "%": "Modulo",
        }

        logger.debug(f"Supported operations: {operations}")
        return operations
