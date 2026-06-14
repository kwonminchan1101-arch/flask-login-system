from flask import Blueprint, render_template, request, redirect, session, url_for, jsonify
from models.user import User
from utils.validators import validate_email, validate_password, validate_username
import requests
import os
from dotenv import load_dotenv

load_dotenv()

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        errors = []
        
        if not validate_username(username):
            errors.append('Username must be 3-20 characters long and alphanumeric')
        
        if not validate_email(email):
            errors.append('Invalid email format')
        
        if not validate_password(password):
            errors.append('Password must be at least 8 characters long')
        
        if password != confirm_password:
            errors.append('Passwords do not match')
        
        if User.email_exists(email):
            errors.append('Email already registered')
        
        if User.username_exists(username):
            errors.append('Username already taken')
        
        if errors:
            return render_template('register.html', errors=errors), 400
        
        # Create user
        user_id = User.create_user(username, email, password)
        
        if user_id:
            session['user_id'] = user_id
            session['username'] = username
            session['email'] = email
            return redirect('/dashboard')
        else:
            return render_template('register.html', errors=['Registration failed']), 500
    
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        
        # Verify credentials
        user = User.verify_password(email, password)
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['email'] = user['email']
            return redirect('/dashboard')
        else:
            return render_template('login.html', error='Invalid email or password'), 401
    
    return render_template('login.html')

@auth_bp.route('/google')
def google_login():
    """Redirect to Google OAuth"""
    google_auth_uri = (
        f"https://accounts.google.com/o/oauth2/v2/auth?"
        f"client_id={os.getenv('GOOGLE_CLIENT_ID')}"
        f"&redirect_uri={os.getenv('GOOGLE_REDIRECT_URI')}"
        f"&response_type=code"
        f"&scope=openid%20profile%20email"
    )
    return redirect(google_auth_uri)

@auth_bp.route('/google/callback')
def google_callback():
    """Handle Google OAuth callback"""
    code = request.args.get('code')
    
    if not code:
        return redirect('/auth/login?error=google_auth_failed')
    
    try:
        # Exchange code for token
        token_url = 'https://oauth2.googleapis.com/token'
        token_data = {
            'code': code,
            'client_id': os.getenv('GOOGLE_CLIENT_ID'),
            'client_secret': os.getenv('GOOGLE_CLIENT_SECRET'),
            'redirect_uri': os.getenv('GOOGLE_REDIRECT_URI'),
            'grant_type': 'authorization_code'
        }
        
        token_response = requests.post(token_url, data=token_data)
        token_json = token_response.json()
        
        if 'error' in token_json:
            return redirect('/auth/login?error=google_auth_failed')
        
        # Get user info
        access_token = token_json.get('access_token')
        user_info_url = 'https://www.googleapis.com/oauth2/v2/userinfo'
        headers = {'Authorization': f'Bearer {access_token}'}
        
        user_info_response = requests.get(user_info_url, headers=headers)
        user_info = user_info_response.json()
        
        google_id = user_info.get('id')
        email = user_info.get('email')
        name = user_info.get('name')
        
        # Check if user exists
        existing_user = User.get_user_by_google_id(google_id)
        
        if existing_user:
            # Login existing user
            session['user_id'] = existing_user['id']
            session['username'] = existing_user['username']
            session['email'] = existing_user['email']
        else:
            # Check if email exists
            email_user = User.get_user_by_email(email)
            
            if email_user:
                # Link Google ID to existing user
                User.update_google_id(email_user['id'], google_id)
                session['user_id'] = email_user['id']
                session['username'] = email_user['username']
                session['email'] = email_user['email']
            else:
                # Create new user
                username = email.split('@')[0]
                counter = 1
                while User.username_exists(username):
                    username = f"{email.split('@')[0]}{counter}"
                    counter += 1
                
                user_id = User.create_user(username, email, google_id, google_id)
                
                if user_id:
                    session['user_id'] = user_id
                    session['username'] = username
                    session['email'] = email
                else:
                    return redirect('/auth/login?error=google_auth_failed')
        
        return redirect('/dashboard')
    
    except Exception as e:
        print(f"Google OAuth error: {e}")
        return redirect('/auth/login?error=google_auth_failed')

@auth_bp.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect('/auth/login')
