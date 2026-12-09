import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_select_query = """ select * from saeidpython """
cursor.execute(postgres_select_query)
data = cursor.fetchall()
data2 = cursor.fetchone()
print(data)
#print(data2)

for i in data:
    print(i)

# for x in data2:
#     print(x)


