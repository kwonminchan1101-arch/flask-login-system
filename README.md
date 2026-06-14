# Flask Login System

A complete authentication system built with Flask, MySQL, and Google OAuth 2.0.

## Features

✅ **Username/Email + Password Login**
- Bcrypt password hashing for security
- Email validation
- Username and password validation

✅ **Google OAuth 2.0 Integration**
- Seamless Google login
- Automatic user account creation
- Account linking with existing users

✅ **Session Management**
- Flask-Session for secure session handling
- Automatic session expiration
- CSRF protection

✅ **User Dashboard**
- Protected dashboard for logged-in users
- User profile page
- Logout functionality

## Requirements

- Python 3.8+
- MySQL 5.7+
- pip (Python package manager)

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/kwonminchan1101-arch/flask-login-system.git
cd flask-login-system
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup MySQL Database

```bash
# Login to MySQL
mysql -u root -p

# Create database
CREATE DATABASE login_system;
USE login_system;

# Import schema
source sql/schema.sql;
```

### 5. Environment Configuration

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
# Flask Configuration
FLASK_ENV=development
FLASK_SECRET_KEY=your_secret_key_here

# MySQL Configuration
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DB=login_system
MYSQL_PORT=3306

# Google OAuth Configuration
GOOGLE_CLIENT_ID=your_client_id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your_client_secret
GOOGLE_REDIRECT_URI=http://localhost:5000/auth/google/callback
```

### 6. Setup Google OAuth 2.0

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable Google+ API
4. Go to Credentials → Create OAuth 2.0 Client ID
5. Choose "Web application"
6. Add authorized redirect URIs:
   - `http://localhost:5000/auth/google/callback`
   - `http://yourdomain.com/auth/google/callback` (for production)
7. Copy Client ID and Client Secret to `.env`

## Running the Application

```bash
python app.py
```

Application will run at `http://localhost:5000`

## Project Structure

```
.
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .gitignore               # Git ignore file
│
├── config/
│   └── database.py          # Database configuration
│
├── models/
│   └── user.py              # User model and database operations
│
├── routes/
│   ├── auth.py              # Authentication routes (login, register, OAuth)
│   └── dashboard.py         # Dashboard and profile routes
│
├── templates/
│   ├── base.html            # Base template with styling
│   ├── login.html           # Login page
│   ├── register.html        # Registration page
│   ├── dashboard.html       # User dashboard
│   └── profile.html         # User profile page
│
├── utils/
│   └── validators.py        # Input validation functions
│
└── sql/
    └── schema.sql           # Database schema
```

## API Endpoints

### Authentication Routes

- `GET /auth/login` - Login page
- `POST /auth/login` - Process login
- `GET /auth/register` - Registration page
- `POST /auth/register` - Process registration
- `GET /auth/google` - Redirect to Google OAuth
- `GET /auth/google/callback` - Google OAuth callback
- `GET /auth/logout` - Logout user

### Dashboard Routes

- `GET /dashboard` - User dashboard (protected)
- `GET /dashboard/profile` - User profile (protected)

## Security Features

✅ **Password Security**
- Bcrypt hashing with salt
- Minimum 8 characters required

✅ **Session Security**
- Secure cookie settings
- Session signing with secret key
- 7-day expiration

✅ **CSRF Protection**
- Flask-WTF CSRF protection
- Token validation on forms

✅ **Input Validation**
- Email format validation
- Username format validation
- Password strength validation

✅ **OAuth Security**
- Secure token exchange
- HTTPS redirect URI (required in production)

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password LONGBLOB,
    google_id VARCHAR(255) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
```

### Login History Table (Optional)

```sql
CREATE TABLE login_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    login_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_address VARCHAR(45),
    user_agent TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## Troubleshooting

### MySQL Connection Error

```
Error: Can't connect to MySQL server
```

- Check MySQL is running: `sudo service mysql start` (Linux)
- Verify credentials in `.env`
- Check database exists: `SHOW DATABASES;`

### Google OAuth Error

```
Error: google_auth_failed
```

- Verify Client ID and Secret in `.env`
- Check redirect URI matches in Google Cloud Console
- Ensure HTTPS in production

### Session Not Working

- Clear browser cookies
- Check `FLASK_SECRET_KEY` is set
- Verify `flask_session/` directory exists

## Production Deployment

1. **Set FLASK_ENV to production**
   ```bash
   export FLASK_ENV=production
   ```

2. **Generate strong secret key**
   ```python
   import secrets
   print(secrets.token_hex(32))
   ```

3. **Use production database**
   - Separate database server
   - Enable SSL connections

4. **Enable HTTPS**
   - Use Let's Encrypt SSL certificate
   - Force HTTPS redirect

5. **Update Google OAuth URIs**
   - Change redirect URI to `https://yourdomain.com/auth/google/callback`

6. **Use production WSGI server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

## License

MIT License - feel free to use this project for personal and commercial purposes.

## Support

For issues and questions, please create an issue on GitHub.
