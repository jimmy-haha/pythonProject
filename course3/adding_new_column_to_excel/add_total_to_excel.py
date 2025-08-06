import pandas as pd

df = pd.read_excel("file/input.xlsx")
print(df.head())
print(df.describe())

df['Total'] = df['Price'] * df['Quantity']
df.to_excel("file/add_total.xlsx", index=False)