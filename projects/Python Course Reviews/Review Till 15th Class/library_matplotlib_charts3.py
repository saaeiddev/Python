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

# plt.subplot(131)
# plt.bar(names,number)
# plt.subplot(132)
# plt.scatter(names,number)
# plt.subplot(133)
# plt.plot([1,2,3,4],[1,22,55,70])
# plt.show()

import pandas as pd
data = pd.read_csv("pima.csv", header=0, names=['Number','glucose','blood','skinfold','Hour','Body','Diabetes','Age','variable'])
number_ac = data[data["variable"]==1].shape[0]
number_diac = data[data["variable"]==0].shape[0]
print(number_diac)

# * farsi : * barplot * barayeh bimari :

list_number = [number_ac,number_diac]
list_title = ["active","diactive"]
plt.xlabel("pima ----> active, diactive")
plt.ylabel("number case")
plt.title("about pima")
plt.bar(list_number,list_title)
plt.show()


age = data["Age"].drop_duplicates()
List = []
for x in age:
    number = data[data["Age"]==x].shape[0]
    List.append(number)


print(List)
print(age)


# Charts :

plt.scatter(age,number,s=[age])
plt.xlabel("age")
plt.ylabel("number")




