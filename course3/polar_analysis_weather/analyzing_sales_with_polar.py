import polars as pl

df = pl.read_csv("files/sales.csv")

# 求sales, 和 profit的平均值
sales_mean = df['sales'].mean()
profit_mean = df['profit'].mean()


# 去null值
df = df.with_columns([pl.col("sales").fill_null(sales_mean), pl.col("profit").fill_null(profit_mean)])

# 增加一列叫sales_diff
df = df.with_columns((pl.col("sales") - sales_mean).alias("sales_diff"))

# 增加一列叫 months
df = df.with_columns((pl.col("order_date").str.slice(5, 2).cast(int)).alias("month"))

# 按月分组, 计算平均销售额
pivot_diff = df.group_by("month").agg(pl.mean("sales").alias("average_sales"))
print(pivot_diff)


pivot_diff.write_csv("files/pivot_diff_sales.csv")