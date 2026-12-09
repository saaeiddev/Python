import psycopg2 as psql
connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
curosr = connection.cursor()
postgres_insert_query = """ INSERT INTO saeidhost (myhost, website, domain, back_end) VALUES (%s, %s, %s, %s)"""
record_to_insert = ("local", "smartsaeid", "smartsaeid.com", "django")
curosr.execute(postgres_insert_query, record_to_insert)
connection.commit()
connection.close()
