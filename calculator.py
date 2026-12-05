import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b
def log(value, base=None):
    """Return the logarithm of value, using the natural base by default."""
    if value <= 0:
        raise ValueError("logarithm is only defined for positive values")
    if base is None:
        return math.log(value)
    if base <= 0 or base == 1:
        raise ValueError("logarithm base must be positive and not equal to 1")
    return math.log(value, base)
