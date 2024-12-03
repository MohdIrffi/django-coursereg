#Create a database named coursereg using Python library mysql.connector

import mysql.connector

database = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="r0ot1234",
)

#prepare a cursor object using cursor() method
cursorObj = database.cursor()

#execute SQL query using execute() method
cursorObj.execute("CREATE DATABASE IF NOT EXISTS coursereg")

#close the cursor object
cursorObj.close()

print("Database created successfully")