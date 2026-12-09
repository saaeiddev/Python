import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
curosr = connection.cursor()
postgres_insert_query = """ INSERT INTO saeid_smartsss (id, name, lastname, number) VALUES (%s, %s, %s, %s)"""
record_to_query = ("saeid", "new", "talnets", 100000000000)
curosr.execute(postgres_insert_query, record_to_query)
connection.commit()
connection.close()

