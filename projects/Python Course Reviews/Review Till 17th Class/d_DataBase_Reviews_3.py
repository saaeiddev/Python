import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_select_query = """ select * from saeidprogramming """
cursor.execute(postgres_select_query)
data = cursor.fetchall()
print(data)
