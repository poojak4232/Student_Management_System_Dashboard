
import pandas as pd
from db_config import get_db_connection


# ==========================================
# 1. CREATE STUDENT TABLE
# ==========================================

def create_table():

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS students (

        student_id INT AUTO_INCREMENT PRIMARY KEY,

        name VARCHAR(100) NOT NULL,

        email VARCHAR(100) NOT NULL UNIQUE,

        gender VARCHAR(20),

        age INT,

        course VARCHAR(100),

        city VARCHAR(100),

        admission_date DATE

    )
    """

    cursor.execute(query)

    connection.commit()

    cursor.close()
    connection.close()


# ==========================================
# 2. GET ALL STUDENTS
# ==========================================

def get_students():

    connection = get_db_connection()

    query = """
    SELECT *
    FROM students
    ORDER BY student_id DESC
    """

    df = pd.read_sql(query, connection)

    connection.close()

    return df


# ==========================================
# 3. ADD NEW STUDENT
# ==========================================

def add_student(name, email, gender, age, course, city, admission_date):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students
    (
        name,
        email,
        gender,
        age,
        course,
        city,
        admission_date
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        name,
        email,
        gender,
        age,
        course,
        city,
        admission_date
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()


# ==========================================
# 4. UPDATE STUDENT
# ==========================================

def update_student(student_id, name, email, gender, age, course, city, admission_date):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    UPDATE students
    SET
        name = %s,
        email = %s,
        gender = %s,
        age = %s,
        course = %s,
        city = %s,
        admission_date = %s

    WHERE student_id = %s
    """

    values = (
        name,
        email,
        gender,
        age,
        course,
        city,
        admission_date,
        student_id
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()


# ==========================================
# 5. DELETE STUDENT
# ==========================================

def delete_student(student_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    DELETE FROM students
    WHERE student_id = %s
    """

    cursor.execute(query, (student_id,))

    connection.commit()

    cursor.close()
    connection.close()
