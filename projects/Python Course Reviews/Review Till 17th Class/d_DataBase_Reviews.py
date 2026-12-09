import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
cursor.execute(""" CREATE TABLE saeidprogramming (pl text NOT NULL, ide text NOT NULL, syntax text NOT NULL);""")
connection.commit()
connection.close()
