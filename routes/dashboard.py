from flask import Blueprint, render_template, session, redirect
from functools import wraps
from models.user import User

dashboard_bp = Blueprint('dashboard', __name__)

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect('/auth/login')
        return f(*args, **kwargs)
    return decorated_function

@dashboard_bp.route('/', methods=['GET'])
@login_required
def dashboard():
    """User dashboard"""
    user_id = session.get('user_id')
    user = User.get_user_by_id(user_id)
    
    if not user:
        session.clear()
        return redirect('/auth/login')
    
    return render_template('dashboard.html', user=user)

@dashboard_bp.route('/profile', methods=['GET'])
@login_required
def profile():
    """User profile page"""
    user_id = session.get('user_id')
    user = User.get_user_by_id(user_id)
    
    if not user:
        session.clear()
        return redirect('/auth/login')
    
    return render_template('profile.html', user=user)
