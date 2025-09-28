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
- **PythonAnywhere Ready**: Pre-configured for easy deployment

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/flask-auth-api.git
cd flask-auth-api
```

### 2. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Copy environment template
cp env.example .env

# Edit .env with your settings
# Update SECRET_KEY, JWT_SECRET_KEY, and other variables
```

### 4. Run the Application

```bash
python app.py
```

The API will be available at: `http://localhost:5000`

## API Endpoints

### Authentication Endpoints

- `POST /api/v1/auth/signup` - User registration
- `POST /api/v1/auth/login` - User authentication
- `GET /api/v1/auth/profile` - Get user profile (protected)
- `GET /api/v1/auth/protected` - Test protected route

## Testing

### Run Tests

```bash
# Test the API locally
python test_api.py

# Or run the test suite
python run_tests.py
```

### Test with cURL

```bash
# Signup
curl -X POST http://localhost:5000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "TestPassword123"
  }'

# Login
curl -X POST http://localhost:5000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "TestPassword123"
  }'
```

## Deployment

### PythonAnywhere Deployment

This API is pre-configured for easy deployment to PythonAnywhere:

1. **Prepare for deployment**:
   ```bash
   # Windows
   deploy.bat
   
   # Linux/Mac
   ./deploy.sh
   ```

2. **Follow the deployment guide**: [README_DEPLOYMENT.md](README_DEPLOYMENT.md)

3. **Detailed instructions**: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

## Project Structure

```
flask-auth-api/
├── app.py                 # Main Flask application
├── wsgi.py               # WSGI entry point for deployment
├── startup.py            # Database initialization
├── requirements.txt      # Development dependencies
├── requirements_pythonanywhere.txt  # Production dependencies
├── deploy.bat           # Windows deployment script
├── deploy.sh            # Linux/Mac deployment script
├── test_api.py          # API testing script
├── run_tests.py         # Test runner
├── config.py            # Configuration management
├── env.example          # Environment variables template
├── auth/                # Authentication module
│   ├── __init__.py
│   └── routes.py        # Auth routes
├── models/              # Database models
│   ├── __init__.py
│   ├── database.py      # Database configuration
│   └── user.py         # User model
├── utils/               # Utility functions
│   ├── __init__.py
│   ├── validators.py    # Input validation
│   └── response_helpers.py # Response formatting
└── docs/               # Documentation
    ├── README.md       # Main documentation
    ├── API.md         # API endpoint documentation
    ├── SETUP.md       # Setup instructions
    ├── CONFIG.md      # Configuration guide
    ├── DEPLOYMENT.md  # Deployment instructions
    └── SECURITY.md    # Security best practices
```

## Security Features

- **Password Hashing**: Bcrypt with configurable rounds
- **JWT Authentication**: Secure token-based authentication
- **Input Validation**: Comprehensive validation and sanitization
- **SQL Injection Prevention**: SQLAlchemy ORM protection
- **CORS Configuration**: Configurable cross-origin policies
- **Environment Variables**: Secure configuration management

## Configuration

The API uses environment variables for configuration. See [docs/CONFIG.md](docs/CONFIG.md) for all available options.

### Required Environment Variables

```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
DATABASE_URL=sqlite:///users.db
```

### Optional Environment Variables

```env
API_BASE_URL=http://localhost:5000
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=True
ENVIRONMENT=development
```

## Database Support

- **SQLite**: Default, no additional setup required
- **PostgreSQL**: Install `psycopg2-binary`
- **MySQL**: Install `PyMySQL`

## Documentation

- [API Documentation](docs/API.md) - Complete endpoint reference
- [Setup Guide](docs/SETUP.md) - Installation and configuration
- [Configuration Guide](docs/CONFIG.md) - All configuration options
- [Deployment Guide](docs/DEPLOYMENT.md) - PythonAnywhere deployment
- [Security Guide](docs/SECURITY.md) - Security best practices
- [Quick Deployment](README_DEPLOYMENT.md) - Fast deployment to PythonAnywhere

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/flask-auth-api/issues)
- **Documentation**: [docs/](docs/)
- **PythonAnywhere Help**: [help.pythonanywhere.com](https://help.pythonanywhere.com)

## Changelog

### v1.0.0
- Initial release
- User authentication (signup/login)
- JWT token support
- PythonAnywhere deployment ready
- Comprehensive documentation
- Security best practices implemented
