import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_insert_query = """ INSERT INTO saeidpython (id, name, last_name, code, degree) VALUES (%s, %s, %s, %s, %s)"""
record_insert_query = ("999", "great", "smart", "999999", "greates")
cursor.execute(postgres_insert_query, record_insert_query)
connection.commit()
connection.close()