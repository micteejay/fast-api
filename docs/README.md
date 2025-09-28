# Flask Authentication API

A comprehensive Flask API for user authentication with signup and login functionality, built with security best practices and full documentation.

## Features

- **User Registration**: Secure signup with email validation and password strength requirements
- **User Login**: JWT-based authentication with token generation
- **Password Security**: Bcrypt hashing for secure password storage
- **Input Validation**: Comprehensive validation for all user inputs
- **Protected Routes**: JWT middleware for securing endpoints
- **Database Integration**: SQLAlchemy ORM with SQLite/PostgreSQL support
- **CORS Support**: Cross-origin resource sharing enabled
- **Error Handling**: Standardized error responses
- **Documentation**: Complete API documentation with examples

## Project Structure

```
api/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── auth/                  # Authentication module
│   ├── __init__.py
│   └── routes.py         # Auth routes (signup, login, profile)
├── models/               # Database models
│   ├── __init__.py
│   ├── database.py       # Database configuration
│   └── user.py          # User model
├── utils/               # Utility functions
│   ├── __init__.py
│   ├── validators.py    # Input validation
│   └── response_helpers.py # Response formatting
└── docs/               # Documentation
    ├── README.md       # This file
    ├── API.md         # API endpoint documentation
    ├── SETUP.md       # Setup instructions
    └── SECURITY.md    # Security considerations
```

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python app.py
   ```

3. **Test the API**
   ```bash
   # Signup
   curl -X POST http://localhost:5000/api/v1/auth/signup \
     -H "Content-Type: application/json" \
     -d '{"username": "testuser", "email": "test@example.com", "password": "Password123"}'

   # Login
   curl -X POST http://localhost:5000/api/v1/auth/login \
     -H "Content-Type: application/json" \
     -d '{"username": "testuser", "password": "Password123"}'
   ```

## API Endpoints

### Authentication Endpoints

- `POST /api/v1/auth/signup` - User registration
- `POST /api/v1/auth/login` - User login
- `GET /api/v1/auth/profile` - Get user profile (protected)
- `GET /api/v1/auth/protected` - Test protected route

## Security Features

- Password hashing with Bcrypt
- JWT token authentication
- Input validation and sanitization
- SQL injection prevention
- CORS configuration
- Environment variable support

## Environment Variables

Create a `.env` file with the following variables:

```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
DATABASE_URL=sqlite:///users.db
API_BASE_URL=http://localhost:5000
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=True
```

## Documentation

- [API Documentation](API.md) - Detailed endpoint documentation
- [Setup Guide](SETUP.md) - Installation and configuration
- [Configuration Guide](CONFIG.md) - Configuration options and environment variables
- [Deployment Guide](DEPLOYMENT.md) - PythonAnywhere deployment instructions
- [Security Guide](SECURITY.md) - Security considerations and best practices

## License

This project is open source and available under the MIT License.
