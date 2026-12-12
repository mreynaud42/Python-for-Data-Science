from load_csv import load
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


def convert_population(value: str):
    """Convert a population string with suffix (k, M, B) into an integer."""
    if value == "":
        return 0

    multiplier = 1

    if value.endswith("k"):
        multiplier = 1000
        value = value[:-1]
    elif value.endswith("M"):
        multiplier = 1000000
        value = value[:-1]
    elif value.endswith("B"):
        multiplier = 1000000000
        value = value[:-1]

    return int(float(value) * multiplier)


def format_population(value, position):
    """Format a numeric population value into a compact string (k, M, B)."""
    if value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.1f}B"
    elif value >= 1_000_000:
        return f"{value / 1_000_000:.1f}M"
    elif value >= 1_000:
        return f"{value / 1_000:.1f}k"
    return str(int(value))


def graph_pop(path: str, countries: list):
    """Load population CSV data and plot projections up to 2050."""
    try:
        assert isinstance(path, str), "path must be str"
        assert isinstance(countries, list), "countries must be str"
    except AssertionError as e:
        print(f"{type(e).__name__}: {e}")
        return None

    data = load(path)
    if data is None:
        return None

    years = data.columns[1:]
    years = years[years <= "2050"]

    data = data.set_index("country")
    try:
        for country in countries:
            country_data = data.loc[country]
            country_data = list(map(convert_population, country_data))
            country_data = country_data[:len(years)]
            plt.plot(years, country_data, label=country)
    except KeyError as e:
        print(f"{type(e).__name__}: {e}")
        return None

    try:
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.xticks(years[::40])
        plt.ylabel("Population")

        plt.gca().yaxis.set_major_formatter(
            FuncFormatter(format_population)
        )

        plt.legend()

        plt.show()
    except (ValueError, TypeError) as e:
        print(f"{type(e).__name__}: {e}")
        return None
