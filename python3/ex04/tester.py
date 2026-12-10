from ft_calculator import calculator


def main() -> None:
    """Test static vector operations."""
    try:
        a = [5, 10, 2]
        b = [2, 4, 3]
        calculator.dotproduct(a, b)
        calculator.add_vec(a, b)
        calculator.sous_vec(a, b)
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
