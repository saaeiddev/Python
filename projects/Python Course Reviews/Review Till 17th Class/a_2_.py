import time as t
import numpy as np
import pandas as pd

print(t.time())
print(t.localtime())


a = np.array([5,6,7,8])
b = np.array([3,3,6,6])
e = np.array([[1,2,3,4], [5,6,7,8]])
print(a)
print(b)
print(e)
print(e[:3])
print(e[:4])
print(e[4:])
print(b[2:])

c = np.ones([3,4])
d = np.arange(21)
print(c)
print(d)

data = {
    "Country":["Iran", "United States", "United Kingdon"],
    "abbr":["Ir", "Us", "Uk"]
}
df = pd.DataFrame(data)
print(df)
print(df.head())
df.to_csv("pima.csv")
data = pd.read_csv("pima.csv")

