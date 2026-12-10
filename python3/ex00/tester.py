from S1E9 import Stark


def main() -> None:
    """Test Character and Stark classes."""
    try:
        ned = Stark("Ned")
        print(ned.__dict__)
        print(ned.is_alive)
        ned.die()
        print(ned.is_alive)
        print(ned.__doc__)
        print(ned.__init__.__doc__)
        print(ned.die.__doc__)
        print("---")
        lyanna = Stark("Lyanna", False)
        print(lyanna.__dict__)
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
