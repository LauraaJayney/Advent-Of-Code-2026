import pandas as pd

df = pd.read_csv("Day 3 - Foggy Forest/input.csv", header=None, names = ["rows"])
forest_plan = df['rows'].apply(lambda x: pd.Series(list(x)))

print(forest_plan)

starting_position = [0, 0]
square_size = 1

while starting_position[1] < forest_plan.shape[0]-1:
    if forest_plan.iloc[starting_position[0], starting_position[1]] == '#':
        print("Position", starting_position, "is a tree!") 
        square_grid = forest_plan.iloc[starting_position[0]:starting_position[0]+square_size, starting_position[1]:starting_position[1]+square_size]
    else:
        starting_position[1] += square_size
        print("Moved to position:", starting_position)