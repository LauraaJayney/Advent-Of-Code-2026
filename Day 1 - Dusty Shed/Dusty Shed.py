import polars as pl

# read csv data
df = pl.read_csv("Day 1 - Dusty Shed\\input.csv", has_header=False)
result = df.group_by('column_0').agg(pl.col('column_0').count().alias("count"))

# part 1 task - 3 most common item codes
common_items = result.sort('count', descending=True).head(3)
y = 1

for x in common_items.iter_rows():
    y = y * x[0]

print('The product of the 3 most common is:', y)

# task 2 - find the 3 least common item codes
least_common = result.sort('count', descending=False).head(3)

z = 1 
for x in least_common.iter_rows():
    z = z * x[0]
print('The product of the 3 least common is:', z)