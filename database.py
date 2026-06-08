import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mahesh@123",
    database="leave_management"
)

cursor = conn.cursor()

# import mysql.connector
# connector= mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Mahesh@123",
# )
# cursor=connector.cursor()
# cursor.execute("show databases")
# cursor.fetchall()