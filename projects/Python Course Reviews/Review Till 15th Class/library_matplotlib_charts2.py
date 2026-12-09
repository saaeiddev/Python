# library ===>> Matplotlib

import matplotlib.pyplot as plt
# plt.plot([1,2,3,4],[1,10,50,120],"r")
# plt.show()
# plt.ylabel("number - buy")
# plt.xlabel("time")
# plt.show()

import numpy as np
number = np.arange(0,5,0.2)
plt.plot(number,number,"ro",number,number**2,"b--",number,number**3,"y^")
plt.show()


names = ["a","b","c"]
number = [10,2,20]
plt.bar(names,number,color="red")
plt.show()


plt.scatter(names,number,color="red")
plt.show()


# SubPlot :

plt.subplot(131)
plt.bar(names,number)
plt.subplot(132)
plt.scatter(names,number)
plt.subplot(133)
plt.plot([1,2,3,4],[1,22,55,70])
plt.show()

