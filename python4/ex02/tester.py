from callLimit import callLimit


def main() -> None:
    """Test the callLimit decorator."""
    try:

        @callLimit(3)
        def f() -> None:
            """Print f()."""
            print("f()")

        @callLimit(1)
        def g() -> None:
            """Print g()."""
            print("g()")

        for _ in range(3):
            f()
            g()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
