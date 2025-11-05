from sqlalchemy import create_engine, Column, String, DateTime
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import sessionmaker
import pymysql

# DB URI
DB_URI = 'mysql+pymysql://flask_user:flask_123@localhost/my_flask_db'

engine = create_engine(DB_URI)
Session = sessionmaker(bind=engine)
session = Session()

# Fix 'role' column in customer
try:
    engine.execute("ALTER TABLE customer ADD COLUMN role VARCHAR(10) DEFAULT 'user'")
    print("Added 'role' column to customer table.")
except OperationalError:
    print("'role' column already exists or some error occurred.")

# Fix 'created_at' and 'updated_at' in book
try:
    engine.execute("ALTER TABLE book ADD COLUMN created_at DATETIME DEFAULT CURRENT_TIMESTAMP")
    engine.execute("ALTER TABLE book ADD COLUMN updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP")
    print("Added 'created_at' and 'updated_at' columns to book table.")
except OperationalError:
    print("'created_at' or 'updated_at' already exists or some error occurred.")
