import pandas as pd
import plotly.express as ps

df = pd.read_csv("employees.csv")

fig = ps.scatter(df, title="Salary VS. performance score by Department",
                 x="PerformanceScore",
                 y="Salary",
                 color="Department")

fig.show()