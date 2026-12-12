from aff_pop import graph_pop


def main():
    "main of tests"
    path: str = "../data/population_total.csv"
    countries: str = ["France", "Belgium"]

    print(graph_pop(path, countries))


if __name__ == "__main__":
    main()
