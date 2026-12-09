import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
curosr = connection.cursor()
curosr.execute(""" CREATE TABLE saeidhost (myhost text NOT NULL, website text NOT NULL, domain text NOT NULL, back_end text NOT NULL);""")
connection.commit()
connection.close()
