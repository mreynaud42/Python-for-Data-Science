
from pandas import DataFrame, read_csv


def load(path: str) -> DataFrame:
    """Load a CSV dataset from path, print its dimensions, and return it."""
    try:
        assert isinstance(path, str), "path must be str"

        data = read_csv(path)
    except (
        AssertionError, FileNotFoundError,
        PermissionError, IsADirectoryError,
    ) as e:
        print(f"{type(e).__name__}: {e}")
        return None

    return data
