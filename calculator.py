"""
calculator.py — A simple calculator module.
"""

def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b."""
    # BUG: No check for division by zero!
    return a / b


def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    # BUG: No check for empty list — will cause ZeroDivisionError!
    total = sum(numbers)
    return total / len(numbers)


def percentage(value, total):
    """Calculate what percentage 'value' is of 'total'."""
    # BUG: No check for total being zero!
    return (value / total) * 100
