from typing import Any


def mean(data: tuple) -> float:
    """Return the arithmetic mean of a non-empty list of numbers."""
    return sum(data) / len(data)


def median(data: tuple) -> float:
    """Return the median of a non-empty list of numbers."""
    data = sorted(data)
    n = len(data)
    middle = n // 2

    if n % 2 == 0:
        return (data[middle - 1] + data[middle]) / 2
    else:
        return data[middle]


def quartile(data: tuple) -> tuple:
    """Return the 25% and 75% quartiles of a list of numbers."""
    data = sorted(data)
    n = len(data)

    return [data[int((n-1)/4)], data[int((3*n-1)/4)]]


def std(data: tuple) -> float:
    """Return the population standard deviation of a non-empty list."""
    return var(data) ** 0.5


def var(data: tuple) -> float:
    """Return the population variance of a non-empty list of numbers."""
    m = mean(data)
    amount = 0

    for x in data:
        amount += (x - m) ** 2
    return amount / len(data)


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Compute and display requested descriptive statistics on *args."""

    for value in kwargs.items():
        match value[1]:
            case "mean":
                print("mean :", mean(args))
            case "median":
                print("median :", median(args))
            case "quartile":
                print("quartile :", quartile(args))
            case "std":
                print("std :", std(args))
            case "var":
                print("var :", var(args))
            case _:
                pass
