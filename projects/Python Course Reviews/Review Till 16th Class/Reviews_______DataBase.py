import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
curosr = connection.cursor()
curosr.execute(""" CREATE TABLE saeid_smartsss (id text NOT NULL, name text NOT NULL, lastname text NOT NULL, number text NOT NULL);""")
connection.commit()
connection.close()

