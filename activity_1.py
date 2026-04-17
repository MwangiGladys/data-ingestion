import mysql.connector
import petl as etl

# 1. SETUP CONNECTION
# Change 'your_password' to the password you use for Workbench
config = {
    'host': '127.0.0.1',
    'user': 'student',  # Change 'root' to 'student'
    'password': '',     # Leave this empty
    'database': 'university_db'
}

try:
    # Connect to MySQL
    connection = mysql.connector.connect(**config)
    
    # 2. CREATE SAMPLE DATA (The 'Load' part of the exercise)
    # We will create a small table for students
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS student_records (id INT, name VARCHAR(50), score INT)")
    cursor.execute("DELETE FROM student_records") # Clear it to start fresh
    cursor.execute("INSERT INTO student_records VALUES (1, 'John Doe', 82), (2, 'Jane Smith', 95)")
    connection.commit()
    print("Success: Sample data created in MySQL Workbench.")

    # 3. EXTRACT USING PETL
    # This pulls the data out of the database into Python
    table1 = etl.fromdb(connection, 'SELECT * FROM student_records')
    print("\n--- Extracted Data ---")
    print(table1)

    # 4. TRANSFORM USING PETL
    # Let's add a column called 'Status' based on the score
    table2 = etl.addfield(table1, 'status', lambda rec: 'Pass' if rec['score'] >= 50 else 'Fail')
    
    # Let's capitalize the names (another transformation)
    table3 = etl.convert(table2, 'name', lambda v: v.upper())

    print("\n--- Transformed Data ---")
    print(table3)

    connection.close()

except mysql.connector.Error as err:
    print(f"Error: {err}")