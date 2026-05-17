"""Buggy Calculator — a minimal calculator with intentional bugs to fix."""

from typing import Union


class DivisionByZeroError(ValueError):
    """Raised when division by zero is attempted."""

    def __init__(self, message: str = "Division by zero is not allowed") -> None:
        self.message = message
        super().__init__(self.message)


def divide(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Divide two numbers.

    Args:
        a: The numerator.
        b: The denominator.

    Returns:
        The result of a / b.

    Raises:
        DivisionByZeroError: If b is zero.
        TypeError: If a or b is not a numeric type.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError(
            f"Both arguments must be numeric, got {type(a).__name__} and {type(b).__name__}"
        )
    if b == 0:
        raise DivisionByZeroError(f"Cannot divide {a} by zero")
    return a / b


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Add two numbers.

    Args:
        a: First addend.
        b: Second addend.

    Returns:
        The sum of a and b.

    Raises:
        TypeError: If a or b is not a numeric type.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError(
            f"Both arguments must be numeric, got {type(a).__name__} and {type(b).__name__}"
        )
    return a + b