import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
cursor = connection.cursor()
postgres_insert_query = """ INSERT INTO saeidprogramming (pl, ide, syntax) VALUES (%s, %s, %s)"""
record_to_insert1 = ("python", "pycharm", "ok")
record_to_insert2 = ("python", "vscode", "ok")
cursor.execute(postgres_insert_query, record_to_insert1, record_to_insert2)
connection.commit()
connection.close()
