
def give_bmi(
    height: list[int | float],
    weight: list[int | float]
) -> list[int | float]:
    """Calculate the BMI for each pair of height and weight."""
    try:
        if not isinstance(height, list) or not isinstance(weight, list):
            raise TypeError("height and weight must be lists")
        if len(height) != len(weight):
            raise TypeError("height and weight must have the same length")

        bmi_list: list[int | float] = []

        for h, w in zip(height, weight):
            if not isinstance(h, (int, float)):
                raise TypeError("height must contain only numbers")
            if not isinstance(w, (int, float)):
                raise TypeError("weight must contain only numbers")
            if not (h == h and w == w):
                raise TypeError("height and weight must be valid numbers")
            if h == float("inf") or w == float("inf"):
                raise TypeError("height and weight must not be infinite")
            if h <= 0 or w <= 0:
                raise TypeError("height and weight must be positive")

            bmi_list.append(w/h**2)

        return bmi_list

    except TypeError as e:
        print(f"{type(e).__name__}: {e}")

    return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return True for each BMI value greater than the specified limit."""
    try:
        if not isinstance(bmi, list):
            raise TypeError("bmi must be a list")
        if not isinstance(limit, int):
            raise TypeError("limit must be an integer")
        if limit < 0:
            raise TypeError("limit must not be negative")

        bmi_limit: list[bool] = list(map(lambda v: v > limit, bmi))

        return bmi_limit

    except TypeError as e:
        print(f"{type(e).__name__}: {e}")

    return []
