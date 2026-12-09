import pandas
import numpy as np
number = np.array([1,2,3,4])
print(type(number))
print(number[2:])
print(number[:3])
print(number[2:3])
print(number)

number_2 = np.array([[1,2,3,4] , [5,6,7,8]])
print(number_2)
print(number_2[:,3][0])
print(number_2[0])
print(number_2.shape) #===> shape : farsi : matris chand dar chand ast
number_2 = number_2.reshape(4,2)
print(number_2)
print(number_2.shape)

number_3 = np.array(15)
print(number_3)

number_4 = np.arange(19)
print(number_4)
number_4 = number_4.reshape(3,5)
print(number_4)
print(number_4.shape)




