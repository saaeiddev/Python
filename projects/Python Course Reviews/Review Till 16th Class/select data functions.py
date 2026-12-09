import psycopg2 as psql   # update ===>> update query
def select_data(name,id):
    connection = psql.connect(host="localhost", port="5432", dbname="postgres", user="postgres", password="SAEID999")
    cursor = connection.cursor()
    sql_update_query = """UPDATE from test_saeid SET name=%s WHERE id= %s;"""
    cursor.execute(sql_update_query, (name, id,))
    connection.commit()
    count = cursor.rowcount
    connection.close()
    #print(count)


# data = select_data()
# print(data)

print(select_data())
update_data("saeid9", "9")
print(select_data())






