import polars as pl

df = pl.read_csv("files/cars.csv")
print(df.describe())

# cylinders 气缸,

# 过滤车4缸车
df_cly_4 = df.filter(pl.col("cylinders") == 4)
print(df_cly_4)

# 求4缸车的平均马力
cly_mean_horsepower = df.group_by("cylinders").agg(pl.col("horsepower").mean())
print(cly_mean_horsepower)
