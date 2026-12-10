from S1E7 import Baratheon, Lannister


def main() -> None:
    """Test Baratheon and Lannister classes."""
    try:
        robert = Baratheon("Robert")
        print(robert.__dict__)
        print(robert.__str__)
        print(robert.__repr__)
        print(robert.is_alive)
        robert.die()
        print(robert.is_alive)
        print(robert.__doc__)
        print("---")
        cersei = Lannister("Cersei")
        print(cersei.__dict__)
        print(cersei.__str__)
        print(cersei.is_alive)
        print("---")
        jaime = Lannister.create_lannister("Jaine", True)
        print(
            f"Name : {jaime.first_name, type(jaime).__name__}, "
            f"Alive : {jaime.is_alive}"
        )
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
