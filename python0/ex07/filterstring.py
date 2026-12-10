import sys


def main():
    """Filter a list of words using a list comprehension and a predicate."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        text: str = sys.argv[1]
        assert all(c.isalnum() or c == " " for c in text), (
            "the arguments are bad"
        )
        S: list[str] = text.split()
        try:
            N: int = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")

        result: list = [word for word in S if (lambda w: len(w) > N)(word)]
        print(result)

    except AssertionError as e:
        print("AssertionError:", e)


if __name__ == "__main__":
    main()
