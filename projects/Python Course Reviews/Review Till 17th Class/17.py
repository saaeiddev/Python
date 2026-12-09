import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
cursor.execute(""" CREATE TABLE saeidfuture (real text NOT NULL, that text NOT NULL, saeid text NOT NULL, brain text NOT NULL, intelligence text NOT NULL);""")
connection.commit()
connection.close()
