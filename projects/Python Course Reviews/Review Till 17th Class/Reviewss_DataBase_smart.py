import psycopg2 as psql 
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
cursor.execute(""" CREATE TABLE saeidpython (id text NOT NULL, name text NOT NULL, last_name text NOT NULL, code text NOT NULL, degree text NOT NULL );""")
connection.commit()
connection.close()
