import os
import sqlite3
import mysql.connector
from mysql.connector import Error as MySQLError
from dotenv import load_dotenv

load_dotenv()

DB_TYPE = os.environ.get('DB_TYPE', 'sqlite').lower()
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_PORT = int(os.environ.get('DB_PORT', 3306))
DB_USER = os.environ.get('DB_USER', 'root')
DB_PASSWORD = os.environ.get('DB_PASSWORD', '')
DB_NAME = os.environ.get('DB_NAME', 'disaster_relief')
SQLITE_DB_PATH = os.environ.get('SQLITE_DB_PATH', 'disaster_relief.db')


class SQLiteCursorWrapper:
    """Wrapper around sqlite3 cursor to mimic mysql.connector dictionary cursor."""
    def __init__(self, cursor):
        self.cursor = cursor

    def execute(self, query, params=()):
        # Convert %s placeholders to ? placeholders for SQLite
        sqlite_query = query.replace('%s', '?')
        return self.cursor.execute(sqlite_query, params)

    def fetchall(self):
        rows = self.cursor.fetchall()
        if not rows:
            return []
        cols = [description[0] for description in self.cursor.description]
        return [dict(zip(cols, row)) for row in rows]

    def fetchone(self):
        row = self.cursor.fetchone()
        if not row:
            return None
        cols = [description[0] for description in self.cursor.description]
        return dict(zip(cols, row))

    def close(self):
        self.cursor.close()


class SQLiteConnWrapper:
    """Wrapper around sqlite3 connection to match mysql connection interface."""
    def __init__(self, conn):
        self.conn = conn

    def cursor(self, dictionary=True):
        return SQLiteCursorWrapper(self.conn.cursor())

    def commit(self):
        self.conn.commit()

    def rollback(self):
        self.conn.rollback()

    def close(self):
        self.conn.close()


def get_db_connection():
    """
    Returns a database connection.
    Attempts MySQL connection first if DB_TYPE is mysql,
    falls back to SQLite if MySQL fails or DB_TYPE is sqlite.
    """
    if DB_TYPE == 'mysql':
        try:
            connection = mysql.connector.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME
            )
            if connection.is_connected():
                return connection
        except MySQLError as e:
            print(f"Warning: MySQL connection failed ({e}). Falling back to SQLite.")

    # SQLite fallback
    try:
        conn = sqlite3.connect(SQLITE_DB_PATH)
        conn.row_factory = sqlite3.Row
        wrapped_conn = SQLiteConnWrapper(conn)
        init_sqlite_db(wrapped_conn)
        return wrapped_conn
    except Exception as e:
        print(f"Error connecting to SQLite database: {e}")
        return None


def init_sqlite_db(wrapped_conn):
    """Auto-creates tables and populates seed data in SQLite if not present."""
    cursor = wrapped_conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS affected_individuals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        location TEXT NOT NULL,
        needs TEXT NOT NULL,
        status TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        location TEXT NOT NULL,
        status TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS volunteers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        contact TEXT NOT NULL,
        location TEXT NOT NULL,
        availability TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS aid_distributions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        resource_type TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        distributed_to TEXT NOT NULL,
        date TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    wrapped_conn.commit()

    # Seed data if empty
    cursor.execute("SELECT COUNT(*) as count FROM affected_individuals")
    if cursor.fetchone()['count'] == 0:
        cursor.execute("""
        INSERT INTO affected_individuals (name, age, location, needs, status) VALUES
        ('Maria Lopez', 34, 'Zone A', 'Food, Shelter', 'Pending'),
        ('John Smith', 45, 'Zone B', 'Medical Supplies', 'In Progress'),
        ('Amina Yusuf', 29, 'Zone C', 'Shelter', 'Assisted'),
        ('Chen Wei', 52, 'Zone A', 'Food', 'Pending'),
        ('Fatima Al-Sayed', 40, 'Zone D', 'Medical Supplies, Shelter', 'In Progress');
        """)

    cursor.execute("SELECT COUNT(*) as count FROM resources")
    if cursor.fetchone()['count'] == 0:
        cursor.execute("""
        INSERT INTO resources (type, quantity, location, status) VALUES
        ('Food', 500, 'Warehouse 1', 'Available'),
        ('Shelter', 150, 'Warehouse 2', 'Reserved'),
        ('Medical Supplies', 300, 'Warehouse 3', 'Available'),
        ('Water', 1000, 'Warehouse 1', 'Available'),
        ('Blankets', 200, 'Warehouse 2', 'Depleted');
        """)

    cursor.execute("SELECT COUNT(*) as count FROM volunteers")
    if cursor.fetchone()['count'] == 0:
        cursor.execute("""
        INSERT INTO volunteers (name, contact, location, availability) VALUES
        ('Carlos Mendoza', '+1 555-123-4567', 'Zone A', 'Available'),
        ('Sara Kim', '+1 555-987-6543', 'Zone B', 'Busy'),
        ('David Brown', '+1 555-234-5678', 'Zone C', 'Available'),
        ('Lina Patel', '+1 555-345-6789', 'Zone D', 'Unavailable'),
        ('Mohamed Hassan', '+1 555-456-7890', 'Zone A', 'Available');
        """)

    cursor.execute("SELECT COUNT(*) as count FROM aid_distributions")
    if cursor.fetchone()['count'] == 0:
        cursor.execute("""
        INSERT INTO aid_distributions (resource_type, quantity, distributed_to, date) VALUES
        ('Food', 100, 'Maria Lopez', '2024-06-01'),
        ('Shelter', 20, 'Amina Yusuf', '2024-06-02'),
        ('Medical Supplies', 50, 'John Smith', '2024-06-03'),
        ('Water', 200, 'Zone B Community', '2024-06-04'),
        ('Blankets', 30, 'Zone D Families', '2024-06-05');
        """)

    wrapped_conn.commit()
    cursor.close()