import psycopg2 as psql
connection = psql.connect(host="62.220.100.170", port="20543", dbname="test_mo", user="test", password="test123456")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE test_saeiddehghaan696969 (id text NOT NUll, name text NOT NULL, lastname text NOT NULL, code text NULL);""")
connection.commit()
connection.close()
