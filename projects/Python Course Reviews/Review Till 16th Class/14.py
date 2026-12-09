import psycopg2 as psql
connection = psql.connect(host="127.0.0.1", port="5432", dbname="smartsaeids", user="smartman", password="[REDACTED]")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE test_saeidxxx999 (id text NOT NUll, name text NOT NULL, lastname text NOT NULL, code text NULL);""")
connection.commit()
connection.close()


