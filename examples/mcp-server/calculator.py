"""Pure validation and calculation logic for the local MCP teaching tool."""
import math


def _finite_number(value: object, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} must be a finite number")
    try:
        number = float(value)
    except (OverflowError, ValueError):
        raise ValueError(f"{label} must be a finite number") from None
    if not math.isfinite(number):
        raise ValueError(f"{label} must be a finite number")
    return number


def add_numbers(a: object, b: object) -> float:
    """Add two finite numeric inputs without side effects."""
    first = _finite_number(a, "a")
    second = _finite_number(b, "b")
    result = first + second
    if not math.isfinite(result):
        raise ValueError("sum must be a finite number")
    return result
