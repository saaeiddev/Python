import random
import time as t
import requests

file = open("pypro.text", "w+")
file.write("python programming language")
file.close()

List_1 = ["postgres", "sql", "oracle", "microsoft_sql_server"]
List_1.insert(1, "PgAdmin")
List_1.insert(5, "Ok")
List_1.append("DataBase")
List_1.extend(["host", "port", "dbname", "user", "password"])
print(List_1)

for x in List_1:
    print(len(x))
    print(x)
    print(x, "Ok")
    print(random.choice(x))
    print(random.choices(x))
    #t.sleep(2)

url = "https://www.digikala.com"
data = requests.get(url)
print(data.text)



