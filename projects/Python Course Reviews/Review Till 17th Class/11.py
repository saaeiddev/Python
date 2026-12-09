# make fake records in database tables
import psycopg2 as psql
import random
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_insert_query = """ INSERT INTO smartsaeid (id, name, last_name) VALUES (%s,%s,%s) """
record_to_insert = ("saeid", "talent", "999")
cursor.execute(postgres_insert_query, record_to_insert)

for x in range(7, 17):
    name = ""
    for j in range(6):
        name += chr(random.randint(65, 90))

    lastname = ""
    for j in range(10):
        lastname += chr(random.randint(65, 90))

    id = ""
    for j in range(10):
        id += chr(random.randint(65, 90))
        print(str(id), name, lastname)
        record_to_insert = (str(id), name, lastname)
        cursor.execute(postgres_insert_query, record_to_insert)
        connection.commit()

connection.close()





