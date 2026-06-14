import bcrypt
from datetime import datetime
from config.database import db

class User:
    def __init__(self, username=None, email=None, password=None, google_id=None):
        self.username = username
        self.email = email
        self.password = password
        self.google_id = google_id
    
    @staticmethod
    def create_user(username, email, password, google_id=None):
        """Create a new user"""
        try:
            # Hash password
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            
            query = """
            INSERT INTO users (username, email, password, google_id, created_at, updated_at)
            VALUES (%s, %s, %s, %s, NOW(), NOW())
            """
            params = (username, email, hashed_password, google_id)
            
            connection = db.connect()
            cursor = connection.cursor()
            cursor.execute(query, params)
            connection.commit()
            
            user_id = cursor.lastrowid
            cursor.close()
            connection.close()
            
            return user_id
        except Exception as e:
            print(f"Error creating user: {e}")
            return None
    
    @staticmethod
    def get_user_by_email(email):
        """Get user by email"""
        connection = db.connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        return user
    
    @staticmethod
    def get_user_by_username(username):
        """Get user by username"""
        connection = db.connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        return user
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        connection = db.connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        return user
    
    @staticmethod
    def get_user_by_google_id(google_id):
        """Get user by Google ID"""
        connection = db.connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE google_id = %s", (google_id,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        return user
    
    @staticmethod
    def verify_password(email, password):
        """Verify user password"""
        user = User.get_user_by_email(email)
        if user and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
            return user
        return None
    
    @staticmethod
    def update_google_id(user_id, google_id):
        """Update user's Google ID"""
        try:
            connection = db.connect()
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE users SET google_id = %s, updated_at = NOW() WHERE id = %s",
                (google_id, user_id)
            )
            connection.commit()
            cursor.close()
            connection.close()
            return True
        except Exception as e:
            print(f"Error updating Google ID: {e}")
            return False
    
    @staticmethod
    def email_exists(email):
        """Check if email exists"""
        return User.get_user_by_email(email) is not None
    
    @staticmethod
    def username_exists(username):
        """Check if username exists"""
        return User.get_user_by_username(username) is not None
