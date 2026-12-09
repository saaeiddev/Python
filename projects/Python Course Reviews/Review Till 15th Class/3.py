import matplotlib.pyplot as plt
Pls = ["Java", "Kotlin", "Python"]
Years = [2018, 2019, 2020]
plt.bar(Pls, Years, color="red")
plt.xlabel("time")
plt.ylabel("favorite")
plt.title("programming languages")
plt.show()