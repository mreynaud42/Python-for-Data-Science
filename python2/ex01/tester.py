from aff_life import graph_country


def main():
    """Run the life expectancy plot for France."""
    path: str = "../data/life_expectancy_years.csv"
    country: str = "France"

    print(graph_country(path, country))


if __name__ == "__main__":
    main()
