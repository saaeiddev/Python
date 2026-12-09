import psycopg2 as psql
def select_data():
    connection = psql.connect(host="62.220.100.170", port="20543", dbname="test_mo", user="test", password="test123456")
    cursor = connection.cursor()
    sql_delete_query = """Delete from test_moj where id = %s"""
    cursor.execute(sql_delete_query)
    connection.commit()
    count = cursor.rowcount
    print(count)

data = select_data()
print(data)



