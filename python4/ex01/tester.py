from in_out import outer
from in_out import square
from in_out import pow


def main() -> None:
    """Test outer, square, and pow functions."""
    try:
        my_counter = outer(3, square)
        print(my_counter())
        print(my_counter())
        print(my_counter())
        print("---")
        another_counter = outer(1.5, pow)
        print(another_counter())
        print(another_counter())
        print(another_counter())
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
