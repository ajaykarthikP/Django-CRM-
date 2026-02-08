import mysql.connector

database = mysql.connector.connect(
    host="localhost",
    user="root",
    password="111"
)

cursorobject = database.cursor()

cursorobject.execute("CREATE DATABASE IF NOT EXISTS crm_db")

print("all done!")
