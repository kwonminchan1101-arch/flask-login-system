import os
import MySQLdb
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        self.host = os.getenv('MYSQL_HOST', 'localhost')
        self.user = os.getenv('MYSQL_USER', 'root')
        self.password = os.getenv('MYSQL_PASSWORD', '')
        self.db = os.getenv('MYSQL_DB', 'login_system')
        self.port = int(os.getenv('MYSQL_PORT', 3306))
        self.connection = None
    
    def connect(self):
        """Create a database connection"""
        try:
            self.connection = MySQLdb.connect(
                host=self.host,
                user=self.user,
                passwd=self.password,
                db=self.db,
                port=self.port
            )
            return self.connection
        except MySQLdb.Error as e:
            print(f"Database connection error: {e}")
            return None
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
    
    def execute_query(self, query, params=None):
        """Execute a query"""
        try:
            cursor = self.connection.cursor(MySQLdb.cursors.DictCursor)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return cursor
        except MySQLdb.Error as e:
            print(f"Query execution error: {e}")
            return None
    
    def fetch_one(self, query, params=None):
        """Fetch one result"""
        cursor = self.execute_query(query, params)
        if cursor:
            return cursor.fetchone()
        return None
    
    def fetch_all(self, query, params=None):
        """Fetch all results"""
        cursor = self.execute_query(query, params)
        if cursor:
            return cursor.fetchall()
        return None

# Singleton instance
db = Database()
