import psycopg2 as psql
import random
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_select_query = """ select * from smartsaeid"""
cursor.execute(postgres_select_query)
data = cursor.fetchall()
connection.close()

for i in data:
    print(i[3])
    if "5" in i[3]:
        print(i)