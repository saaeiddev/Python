import psycopg2 as psql   # update ===>> update query
def update_data(name,id):
    connection = psql.connect(host="62.220.100.170", port="20543", dbname="test_mo", user="test", password="test123456")
    cursor = connection.cursor()
    sql_update_query = """UPDATE test_moj SET name=%s WHERE id= %s;"""
    cursor.execute(sql_update_query, (name, id,))
    connection.commit()
    count = cursor.rowcount
    connection.close()

# print(select_data())
update_data("saeiddehghan", "12")
# print(select_data())






