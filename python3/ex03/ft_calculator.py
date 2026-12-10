
class calculator:
    """Calculator class for vector and scalar arithmetic operations."""

    def __init__(self, vector: list):
        """Initialize the calculator with a vector."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add a scalar to each element of the vector and print the result."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply each element of the vector by a scalar and print."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract a scalar from each element of the vector and print."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide each element of the vector by a non-zero scalar and print."""
        if object == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        self.vector = [x / object for x in self.vector]
        print(self.vector)
