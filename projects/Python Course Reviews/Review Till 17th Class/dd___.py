import psycopg2 as psql
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
cursor.execute(""" CREATE TABLE saeidpl (name text NOT NULL, lastname text NOT NULL, number text NOT NULL, birthdate text NOT NULL, code text NOT NULL);""")
connection.commit()
connection.close()

Brands = ["Samsung", "Google", "Microsoft"]
Develpment = [333, 666, 999]

plt.bar(Brands, Develpment, color="red")
plt.xlabel("Best Technology Brands & Companies")
plt.ylabel("Development")
plt.title("Technology")
plt.show()
plt.scatter(Brands, Develpment, color="green")
plt.xlabel("Best Technology Brands & Companies")
plt.ylabel("Development")
plt.title("Technology")
plt.show()

ma = np.array([[1,2,3,4], [5,6,7,8]])
mb = np.array([3,3,6,6])
xx = ma * mb
pp = ma + mb
cc = np.dot(xx, pp)
print(ma)
print(mb)
print(xx)
print(cc)

data = {
    "A_I_Subsets":["Ml", "Ds", "Dm"],
    "Subsets":["Machine_Learning", "Data_Science", "Data_Mining"]
}

df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.columns)
