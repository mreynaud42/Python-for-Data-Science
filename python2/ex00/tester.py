from load_csv import load


def main():
    """Test the load function with life_expectancy_years.csv."""
    print(load("../data/life_expectancy_years.csv"))


if __name__ == "__main__":
    main()
