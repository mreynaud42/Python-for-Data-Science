from DiamondTrap import King


def main() -> None:
    """Test the King class and its property accessors."""
    try:
        joffrey = King("Joffrey")
        print(joffrey.__dict__)
        joffrey.set_eyes("blue")
        joffrey.set_hairs("light")
        print(joffrey.get_eyes())
        print(joffrey.get_hairs())
        print(joffrey.__dict__)
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
