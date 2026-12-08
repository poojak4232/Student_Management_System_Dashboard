import mysql.connector

# MySQL Database Configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "pk4232",
    "database": "student_management"
}

# Database Connection Function
def get_db_connection():
    connection = mysql.connector.connect(**DB_CONFIG)
    return connection
