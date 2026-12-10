
def square(x: int | float) -> int | float:
    """Return the square of x."""
    return x**2


def pow(x: int | float) -> int | float:
    """Return x raised to the power of itself."""
    return x**x


def outer(x: int | float, function) -> object:
    """Return a closure that repeatedly applies function starting from x."""
    count = x

    def inner() -> float:
        """Compute the next iteration of function applied to current value."""
        nonlocal count
        count = function(count)
        return count
    return inner
