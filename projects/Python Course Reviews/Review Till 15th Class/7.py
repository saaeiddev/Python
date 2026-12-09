import numpy as np
import time as t
import datetime as dt
import random
Numbers1 = np.array([1,2,3,4])
Numbers2 = np.array([4,6,8,10])
print(Numbers1)
print(Numbers2)
Numbers3 = np.dot(Numbers1,Numbers2)
print(Numbers3)
a = np.ones([3,4])
print(a)
b = np.arange(20)
print(b)

for x in range(18,22):
    print(random.randint(18,22))
    t.sleep(3)

now = dt.datetime(now)
print(now)

