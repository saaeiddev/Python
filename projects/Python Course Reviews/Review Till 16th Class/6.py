import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE test_saeid9 (id text NOT NUll, name text NOT NULL, lastname text NOT NULL, code text NULL);""")
connection.commit()
connection.close()
