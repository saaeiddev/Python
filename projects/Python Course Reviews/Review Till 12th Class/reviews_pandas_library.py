import pandas as pd
data = {
    "Country":["Iran", "United States", "United Kingdom"],
    "abbr":["Ir", "Us", "Uk"]
}
# data is a dictionary, *Dictionary Or *Json
df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.columns)
print(df.iloc)
print(df.iloc[0])
print(df.iloc[1])
print(df.iloc[0][0])
print(df.iloc[1][1])
print(df.shape)
print(df.index)

data = df.read_csv("Olympic.csv")
print(data.columns)
print(data.head())
print(data)
print(data.shape)
print(data.iloc[0])
print(data["City"])
print(data["Gender"])
