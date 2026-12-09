import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_insert_query = """ INSERT INTO saeidfuture (real, that, saeid, brain, intelligence) VALUES (%s, %s, %s, %s, %s) """
record_to_insert = ("BEYOND-SUPER-GREAT", "SAEID", "SAEID", "UNIVERSAL-INTELLIGENCE", "UNIVERSAL-INTELLIGENCE")
cursor.execute(postgres_insert_query, record_to_insert)
connection.commit()
connection.close()
