import polars as pl

df = pl.read_csv("files/iris.csv")
print(df.head())

print(df.describe())

# filter
df_filtered = df.filter(pl.col("species") == "setosa")
print(df_filtered)

# group
sepal_length_mean = df.group_by("species").agg(pl.col("sepal_length").mean())
print(sepal_length_mean)

df_filtered.write_csv("files/df_filtered_by_species.csv")

