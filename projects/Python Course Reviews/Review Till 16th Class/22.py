import psycopg2 as psql
connection = psql.connect(host="", port="", dbname="", user="", password="")
cursor = connection.cursor()
cursor.execut()
connection.commit()
connection.close()
