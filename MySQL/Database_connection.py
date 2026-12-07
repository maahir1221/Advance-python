import mysql
import mysql.connector

try:
    db_connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="maahir2008",
        port=3306,
    )

    print("connected")
    cursor = db_connection.cursor()
    cursor.execute("CREATE DATABASE mydemo")
    # cursor.execute("CREATE DATABASE mysql_test")
    cursor.execute("SHOW DATABASES")
    cursor.close()
    db_connection.close()

except mysql.connector.Error as error:
    print("Failed to create database", error)








# db_connection = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     passwd="Maahir2008",
# )
#
# print("connected")
# cursor = db_connection.cursor()
# cursor.execute("CREATE DATABASE mydb")
# # cursor.execute("CREATE DATABASE mysql_test")
# cursor.execute("SHOW DATABASES")
# cursor.close()
# db_connection.close()
# for db in cursor:
#     print(db)