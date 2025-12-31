import MySQLdb
import sys

try:
    # Connect to MySQL Server
    db = MySQLdb.connect(host="localhost", user="root", passwd="9934")
    cursor = db.cursor()
    
    # Create DB
    cursor.execute("CREATE DATABASE IF NOT EXISTS library_db")
    print("Database 'library_db' created successfully or already exists.")
    
    db.close()
except MySQLdb.Error as e:
    print(f"Error connecting to MySQL: {e}")
    sys.exit(1)
