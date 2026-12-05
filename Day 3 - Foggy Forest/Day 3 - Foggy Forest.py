import pandas as pd


def find_tree_squares(forest_plan):
    height, width = forest_plan.shape
    tree_positions = [
        (row, column)
        for row in range(height)
        for column in range(width)
        if forest_plan.iat[row, column] == "#"
    ]
    tree_position_set = set(tree_positions)
    squares = set()

    for row, column in tree_positions:
        for other_row, other_column in tree_positions:
            row_delta = other_row - row
            column_delta = other_column - column
            if row_delta == 0 and column_delta == 0:
                continue

            for perpendicular_row, perpendicular_column in (
                (-column_delta, row_delta),
                (column_delta, -row_delta),
            ):
                corners = (
                    (row, column),
                    (other_row, other_column),
                    (row + perpendicular_row, column + perpendicular_column),
                    (
                        other_row + perpendicular_row,
                        other_column + perpendicular_column,
                    ),
                )
                if all(corner in tree_position_set for corner in corners):
                    squares.add(tuple(sorted(corners)))

    return squares


df = pd.read_csv("Day 3 - Foggy Forest/input.csv", header=None, names=["rows"])
forest_plan = df["rows"].apply(lambda row: pd.Series(list(row)))

tree_squares = find_tree_squares(forest_plan)
print("Total number of tree squares found:", len(tree_squares))
