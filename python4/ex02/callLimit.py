from typing import Any


def callLimit(limit: int):
    """Decorator factory limiting function call count."""
    count = 0

    def callLimiter(function):
        """Wrap the target function to enforce the call limit."""

        def limit_function(*args: Any, **kwds: Any):
            """Execute function if below call limit, else print an error."""
            nonlocal count

            if count >= limit:
                print(f"Error: {function} called too many times")
                return None

            count += 1
            return function(*args, **kwds)

        return limit_function

    return callLimiter
