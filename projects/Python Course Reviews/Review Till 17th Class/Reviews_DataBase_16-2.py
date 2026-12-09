import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_select_query = """ select * from saeid_smartsss """
cursor.execute(postgres_select_query)
data = cursor.fetchone()
data2 = cursor.fetchall()
connection.close()
print(data)
for i in data:
    print(i)
print(data2)
for x in data2:
    print(data2)
