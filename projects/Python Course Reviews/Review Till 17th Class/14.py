import matplotlib.pyplot as plt
import pandas as pd
Cpu_model = ["AMD_Ryzen_5_3600", "AMD_Ryzen_7", "AMD_Ryzen_9"]
Cores = [6, 8, 16]

plt.bar(Cpu_model, Cores, color="red")
plt.xlabel("AMD CPU")
plt.ylabel("Development")
plt.title("CPU")
plt.show()

plt.scatter(Cpu_model, Cores, color="orange")
plt.xlabel("AMD CPU")
plt.ylabel("Development")
plt.title("CPU")
plt.show()

plt.subplot(131)
plt.bar(Cpu_model, Cores, color="red")
plt.subplot(132)
plt.scatter(Cpu_model, Cores, color="orange")
plt.show()

data = pd.read_csv("2020_November_General_Election.csv")
print(data)
print(data.head())
print(data.columns)

