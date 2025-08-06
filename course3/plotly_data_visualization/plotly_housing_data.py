import pandas as pd
import plotly.express as px

df = pd.read_csv("houses.csv")

fig = px.scatter(df, x="Size", y="Price", color="Location",
                 title="House price VS House size",
                 hover_data={
                     "Bedrooms": True,
                     "Bathrooms": True,
                     "Age": True,
                     "Size": False
                 })
fig.show()
