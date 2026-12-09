import matplotlib.pyplot as plt

Company = ["Apple", "Google", "Microsoft"]
Net_Worth = ["300b$", "600b$", "900b$"]

plt.bar(Company, Net_Worth, color="red")
plt.xlabel("Time")
plt.ylabel("Invest")
plt.title("Companies")
plt.show()
plt.scatter(Company, Net_Worth, color="brown")
plt.xlabel("Time")
plt.ylabel("Invest")
plt.title("Companies")
plt.show()
