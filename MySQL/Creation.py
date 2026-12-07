import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="maahir2008",
)

cursor = connection.cursor()
# cursor.execute("CREATE DATABASE IF NOT EXISTS apple")
# cursor.execute("USE apple")
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS banana (
#     id INT PRIMARY KEY,
#     name VARCHAR(50),
#     location VARCHAR(50)
# )
# """)
# cursor.execute("DELETE FROM banana")
# connection.commit()
# data = [
#     (1, "Rahul", "Ahmedabad"),
#     (2, "Maahir", "Mumbai"),
#     (3, "Arth", "Delhi"),
#     (4, "Pinocchio", "Pune"),
#     (5, "Karan", "Surat")
# ]
# cursor.executemany("INSERT INTO banana (id, name, location) VALUES (%s, %s, %s)", data)

# connection.commit()
print("Initial Records:")
cursor.execute("SELECT * FROM banana")
for row in cursor.fetchall():
    print(row)

# cursor.execute(
#     "UPDATE banana SET location = %s WHERE id = %s",
#     ("Bangalore", 3)
# )
# connection.commit()
print("\nAfter Update:")
cursor.execute("SELECT * FROM banana")
for row in cursor.fetchall():
    print(row)

# cursor.execute(
#     "DELETE FROM banana WHERE id = %s",
#     (5,)
# )
# connection.commit()

print("\nAfter Delete:")
cursor.execute("SELECT * FROM banana")
for row in cursor.fetchall():
    print(row)


cursor.close()
connection.close()