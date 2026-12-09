import pandas as pd
import numpy as np
number1 = np.array([1,2,3,4]) # *farsi : np.array ===> baraye sakhte matris
print(type(number1))
print(number1[2])
print(number1[:2])
print(number1[2:])
print(number1[:3])
print(number1[2:3])
number2 = np.array([5,6,7,8])
print(number2)
print(type(number2))
numberx = number1 * number2
print(numberx)
numberh = number1 + number2
print(numberh)

print(number1.shape)
print(number2.shape)
print(numberx.shape)
print(numberh.shape)

number2 = np.array(15)
number1 = np.array(20)
print(number2)
print(number1)


numberx = np.arange(18)
numberh = np.arange(19)
print(numberx)
print(numberh)
