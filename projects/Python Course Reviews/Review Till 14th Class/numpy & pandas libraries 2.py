import numpy as np
number1 = np.array([1,2,3,4]) # ===> *farsi : baraye sakhte matris
number2 = np.arange(4)
print(number1-number2)
print(number2-number1)
print(number1*2)
print(number1*number2)
print(np.dot(number1,number2)) # ===> *farsi : Zarbe Matrisi

number3 = np.ones((2,3))
number4 = np.array([1,2,3,4],[5,6,7,8])
print(number3)
print(number3.sum(axis=0))
print(number3.min(axis=1))
# print(np.linalg.det(number4))


