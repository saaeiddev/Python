import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
curosr = connection.cursor()
postgres_select_query = """ select * from saeidhost """
curosr.execute(postgres_select_query)
data = curosr.fetchall()
print(data)
