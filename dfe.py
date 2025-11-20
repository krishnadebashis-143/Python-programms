import mysql.connector
import re

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password"
)

cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS newdb")
print("Database created successfully (if not exists)!")
conn.close()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="newdb"
)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS newuser (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    age INT,
    address VARCHAR(100),
    phone_number VARCHAR(15)
)
""")
print("Table created successfully!")

def is_valid_username(name):
    return name.isalnum() and not name[0].isdigit() and not name.isdigit()

def is_valid_age(age):
    return age.isdigit() and int(age) > 10

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

username = input("Enter username: ")
while not is_valid_username(username):
    print("❌ Invalid username! It must be alphanumeric and not start with a number.")
    username = input("Enter username again: ")

age = input("Enter age: ")
while not is_valid_age(age):
    print("❌ Invalid age! It should be a number greater than 10.")
    age = input("Enter age again: ")

address = input("Enter address: ")

phone = input("Enter phone number: ")
while not is_valid_phone(phone):
    print("❌ Invalid phone number! It must be exactly 10 digits.")
    phone = input("Enter phone number again: ")

query = "INSERT INTO newuser (username, age, address, phone_number) VALUES (%s, %s, %s, %s)"
values = (username, int(age), address, phone)
cursor.execute(query, values)
conn.commit()

print("\n✅ Data inserted successfully!")

cursor.execute("SELECT * FROM newuser")
for row in cursor.fetchall():
    print(row)

conn.close()
