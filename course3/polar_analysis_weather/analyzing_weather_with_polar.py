import polars as pl

df = pl.read_csv("files/weather.csv")

# 求温度和湿度的平均值
mean_temperature = df["temperature"].mean()
mean_humidity = df["humidity"].mean()
print(mean_temperature)
print(mean_humidity)

# 处理表格空数据
df = df.with_columns(
    [pl.col("temperature").fill_null(mean_temperature), pl.col("humidity").fill_null(mean_humidity)])

# 只用pandas实现
# df['temperature'] = df['temperature'].fill_null(mean_temperature)
# df["humidity"] = df["humidity"].fill_null(mean_humidity)

# 添加一个温差列
df = df.with_columns((pl.col("temperature") - mean_temperature).alias("tem_diff"))

# 添加一个月份列
df = df.with_columns((pl.col("date").str.slice(5, 2).cast(pl.Int32)).alias("month"))

# 按照月份分组, 然后求出平局气温
pivot_df = df.group_by("month").agg(pl.mean("temperature").alias("average_temperature"))
pivot_df.write_csv("files/pivot_df.csv")

print(pivot_df)
