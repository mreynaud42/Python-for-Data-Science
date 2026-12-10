from load_image import ft_load


def main():
    """Test the ft_load function."""
    tests: list[str] = [
        "../image/landscape.jpg",
        "../image/animal.jpeg",
        "load_image.py",
        "no_file",
        "no_access.jpg",
        "..",
        {},
    ]

    for t in tests:
        print(ft_load(t))
        print("-" * 50)
        print()


if __name__ == "__main__":
    main()
