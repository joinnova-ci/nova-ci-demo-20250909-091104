"""
Calculator Module - Working Version
===================================

A simple calculator with basic operations.
All functions are working correctly.
"""


def add(a, b):
    """Add two numbers together."""
    return a + b


def subtract(a, b):
    """Subtract b from a.""" 
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    """Raise a to the power of b."""
    return a ** b


def modulo(a, b):
    """Get remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot modulo by zero")
    return a % b


def absolute(a):
    """Get absolute value of a number."""
    return abs(a)


def maximum(a, b):
    """Return the larger of two numbers."""
    return max(a, b)


def minimum(a, b):
    """Return the smaller of two numbers."""
    return min(a, b)


def average(numbers):
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)
