import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import time as t
import requests


a = np.array([1,2,3,4])
b = np.array([11,12,13,14])
c = np.arange(20)
print(a)
print(b)
print(c)


data = {
    "Library":["pandas", "numpy", "matplotlib", "psycopg2"],
    "abbr":["pd", "np", "plt", "psql"]
}

df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.columns)

for x in range(20):
    print(x)
   # t.sleep(3)

print(t.time())
print(t.localtime())


Company = ["Google", "Microsoft", "Apple"]
NetWorths = ["3345b$", "3566775b$", "3476b$"]

plt.bar(Company, NetWorths, color="red")
plt.show()
plt.scatter(Company, NetWorths, color="orange")
plt.show()


url = "https://www.wikipedia.org"
data1 = requests.get(url)
data1_j = data1.json()
print(data1_j)

