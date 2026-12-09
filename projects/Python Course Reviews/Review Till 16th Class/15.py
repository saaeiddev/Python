import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests
import random
import time as t
a = np.array([1,2,3,4])
b = np.array([3,3,6,6])
c = np.dot(a,b)
d = a * b
e = np.ones([6,6])
f = np.arange(21)
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

data = {
    "Series":["A", "S", "Note"],
    "Model":["Galaxy-A70", "Galaxy-S10", "Galaxy-Note20-Ultra"]
}

df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.columns)

# Best Camera Brands Today – Top 10 Camera Manufacturers

Camera_Name = ["Canon", "Nikon", "Sony"]
Time = [2020, 2019, 2018]
plt.bar(Camera_Name, Time, color="red")
plt.xlabel("Time")
plt.ylabel("Camera")
plt.title("Best Camera Brands Today – Top 10 Camera Manufacturers")
plt.show()
plt.scatter(Camera_Name, Time, color="green")
plt.xlabel("Time")
plt.ylabel("Camera")
plt.title("Best Camera Brands Today – Top 10 Camera Manufacturers")
plt.show()

# url = "https://www.digikala.com/"
# data1 = requests.get(url)
# data_j = data1.json()
# print(data1.text)
# print(data_j)

a = range(120, 160)
for x in a:
    print(chr(x))
    t.sleep(1)

print(random.randint(100, 600))
print(random.uniform(3.3, 10.60))






