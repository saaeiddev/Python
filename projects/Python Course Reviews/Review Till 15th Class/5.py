import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests as r

data = {
    "Series":["A", "S", "Note"],
    "Model":["Galaxy-A70", "Galaxy-S10", "Galaxy-Note20-Ultra"]
} # data is a dictionary --- dictionary or json

df = pd.DataFrame(data)
print(df)
print(df.columns)
print(df.head())


Interpreter = ["php", "matlab"]
Numbers = [300, 600]
plt.bar(Interpreter, Numbers, color="red")
plt.xlabel("Time")
plt.ylabel("Develop")
plt.title("Interpreter Programming Languages")
plt.show()
plt.scatter(Interpreter, Numbers, color="chocolate")
plt.xlabel("Time")
plt.ylabel("Develop")
plt.title("Interpreter Programming Languages")
plt.show()
plt.subplot(131)
plt.bar(Interpreter, Numbers, color="red")
plt.subplot(132)
plt.scatter(Interpreter, Numbers, color="chocolate")
plt.subplot(133)
plt.plot([1,2,3,4],[1,22,55,70])
plt.show()



