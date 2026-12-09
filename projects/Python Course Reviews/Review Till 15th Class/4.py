import matplotlib.pyplot as plt
Company = ["Google", "Microsoft", "Apple"]
Brand_Value = ["$352 billion", "$327 billion", "$324 billion"]
plt.bar(Company, Brand_Value, color="red")
plt.title("World's Best Technology Companies")
plt.xlabel("Time")
plt.ylabel("Value")
plt.show()
plt.scatter(Company, Brand_Value, color="orange")
plt.title("World's Best Technology Companies")
plt.xlabel("Time")
plt.ylabel("Value")
plt.show()

# SubPlot :

plt.subplot(131)
plt.bar(Company,Brand_Value)
plt.subplot(132)
plt.scatter(Company,Brand_Value)
plt.subplot(133)
plt.plot([2,4,6,8],[1,22,55,70])
plt.show()


