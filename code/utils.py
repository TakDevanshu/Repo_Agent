def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def multiply(a, b):
    """Return the multiplication of two numbers."""
    return a * b


def divide(a, b):
    """
    Divide a by b.
    Returns None if b is zero.
    """
    if b == 0:
        return None
    return a / b
