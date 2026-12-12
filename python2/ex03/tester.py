from projection_life import projection_of_life_expectancy


def main():
    "main of tests"
    path1: str = (
        "../data/income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    )
    path2: str = "../data/life_expectancy_years.csv"
    year: str = "1900"

    projection_of_life_expectancy(path1, path2, year)


if __name__ == "__main__":
    main()
