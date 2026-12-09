import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_insert_query = """ INSERT INTO smartpy (id, name, last_name, number) VALUES (%s, %s, %s, %s) """
record_to_insert = ("smart", "saaeid", "talentsss", 9)
cursor.execute(postgres_insert_query, record_to_insert)
connection.commit()
connection.close()
