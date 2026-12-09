import numpy as np
import pandas as pd
import time as t

data = {
    "Country":["Iran", "United States", "United Kingdom"],
    "abbr":["Ir", "Us", "Uk"]
}

df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.columns)

number1 = np.array([1,2,3,4])
number2 = np.array([3,6,8,10])
print(number1)
print(number2)
number3 = np.dot(number1,number2)
print(number3)
a = np.arange(20)
b = np.ones([3,3])
print(a)
print(b)
print(type(a))
print(type(b))

print(t.time())
print(t.localtime())
print(t.clock(3))



