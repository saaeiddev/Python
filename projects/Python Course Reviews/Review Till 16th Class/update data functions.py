import psycopg2 as psql   # update ===>> update query
def update_data(name,id):
    connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
    cursor = connection.cursor()
    sql_update_query = """UPDATE postgres SET name=%s WHERE id= %s;"""
    cursor.execute(sql_update_query, (name, id,))
    connection.commit()
    count = cursor.rowcount
    connection.close()

# print(select_data())
update_data("saeid", "100")
# print(select_data())






