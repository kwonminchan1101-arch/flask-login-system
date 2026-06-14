import re
from email_validator import validate_email as email_validator, EmailNotValidError

def validate_email(email):
    """Validate email format"""
    try:
        valid = email_validator(email)
        return True
    except EmailNotValidError:
        return False

def validate_password(password):
    """Validate password strength"""
    # Minimum 8 characters
    if len(password) < 8:
        return False
    return True

def validate_username(username):
    """Validate username format"""
    # 3-20 characters, alphanumeric and underscore
    pattern = r'^[a-zA-Z0-9_]{3,20}$'
    return re.match(pattern, username) is not None
