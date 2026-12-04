import polars as pl

with open("Day 2 - Fulminating Farmland/input.txt") as input_file:
    input_string = input_file.read().strip()

df = pl.DataFrame({"character": list(input_string)})

order = ['r', 'o', 'y', 'g', 'b', 'v']

# section 1

previous_index = 0
difference = 0

for i in df["character"]:
    curr_index = order.index(i)
    if (curr_index - previous_index) <= 0:
        distance = (curr_index - previous_index) + 6
    else:
        distance = curr_index - previous_index
    difference += distance
    previous_index = curr_index

print('Standard travelled distance is', str(difference))

# section 2

remaining_indices = set(range(len(order)))
sorted_characters = []
previous_index = 0

while remaining_indices:
    curr_index = max(
        remaining_indices,
        key = lambda index: (index - previous_index) % len(order) or len(order)
    )
    sorted_characters.append(order[curr_index])
    remaining_indices.remove(curr_index)
    previous_index = curr_index

rank = {character: index for index, character in enumerate(sorted_characters)}
sorted_characters = sorted(
    df["character"].to_list(),
    key = rank.__getitem__,
)

previous_index = 0
optimised_difference = 0

for i in sorted_characters:
    curr_index = order.index(i)
    if (curr_index - previous_index) <= 0:
        distance = (curr_index - previous_index) + 6
    else:
        distance = curr_index - previous_index
    optimised_difference += distance
    previous_index = curr_index

print('Optimized travelled distance is', str(optimised_difference))

