import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_insert_query = """ INSERT INTO saeidpl (name, lastname, number, birthdate, code) VALUES (%s, %s, %s, %s, %s) """
record_to_query = ("saeid", "dehghan", 9103980037, 1998, 999)
cursor.execute(postgres_insert_query, record_to_query)
connection.commit()
connection.close()
