import numpy as np
import pandas as pd
a = np.array([1,2,3,4])
b = np.array([3,6,9,9])
print(np.dot(a,b))

c = np.arange(19)
d = np.ones((3,3))
print(c)
print(d)

data = {
    "Country":["Iran", "United States", "United Kingdom"],
    "abbr":["Ir", "Us", "Uk"]
}
df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.columns)
print(df.describe())
