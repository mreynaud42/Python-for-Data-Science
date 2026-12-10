
def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D array, slice it, print new shape and return."""
    try:
        if not isinstance(family, list):
            raise TypeError("family must be a list")
        if not isinstance(start, int):
            raise TypeError("start must be an integer")
        if not isinstance(end, int):
            raise TypeError("end must be an integer")
        if len(family) == 0:
            raise TypeError("family must contain at least one element")

        result: list = family[start:end]
        assert len(result) != 0, "result contains no elements"
        print(f"My shape is : ({len(family)}, {len(family[0])})")
        print(f"My new shape is : ({len(result)}, {len(result[0])})")

        return result

    except (AssertionError, TypeError) as e:
        print(f"{type(e).__name__}: {e}")

    return []
