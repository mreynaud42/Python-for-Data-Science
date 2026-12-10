from give_bmi import give_bmi, apply_limit


def main():
    """Test give_bmi and apply_limit functions."""
    tests: list[tuple[list[int | float], list[int | float], int]] = [
        [[2.71, 1.15], [165.3, 38.4], 26],
        [[2], [1], 26],
        [[2.7], [6], 26],
        [[2.71], [165.3, 38.4], 26],
        [["2.71"], [165.3], 26],
        [[[]], [165.3], 26],
        [5, [165.3], 26],
        [[-2], [-1.3], 26],
        [[0], [0], 26],
        [[1], [float("nan")], 10],
        [[float("nan")], [1], 10],
        [[float("nan")], [float("nan")], 10],
        [[1], [float("inf")], 10],
        [[float("inf")], [1], 10],
        [[float("inf")], [float("inf")], 10],
        [[], [], 0],
        [[2.71, 1.15], [165.3, 38.4], -26],
        [[2.71, 1.15], [165.3, 38.4], 0],
        [[2], [1], 22.],
        [[2], [1], {}],
        [[2], [True], True],
    ]

    for height, weight, limit in tests:
        bmi = give_bmi(height, weight)
        print(height, weight, "=>", bmi)
        print(limit, "=>", apply_limit(bmi, limit))
        print()


if __name__ == "__main__":
    main()
