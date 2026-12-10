from typing import Any


def all_thing_is_obj(object: Any) -> int:
    """Print the type of the given object and return 42."""

    if isinstance(object, (list, tuple, set, dict)):
        print(f"{type(object).__name__.capitalize()} : {type(object)}")
    elif isinstance(object, str):
        print(f"{object} is in the kitchen : {type(object)}")
    else:
        print("Type not found")

    return 42
