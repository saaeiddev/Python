import pandas as pd
data = pd.read_csv("pima.csv")
print(data.head())
print(data.columns)

data2 = pd.to_csv("pima.csv")
