# Configuration Guide

Complete guide for configuring the Flask Authentication API.

## Configuration Files

### 1. config.py

The main configuration file that centralizes all settings:

```python
# API Configuration
API_BASE_URL = os.environ.get('API_BASE_URL', 'http://localhost:5000')
API_VERSION = 'v1'
API_PREFIX = f'/api/{API_VERSION}'

# Authentication endpoints
AUTH_ENDPOINTS = {
    'signup': f'{API_PREFIX}/auth/signup',
    'login': f'{API_PREFIX}/auth/login',
    'profile': f'{API_PREFIX}/auth/profile',
    'protected': f'{API_PREFIX}/auth/protected'
}

# Full URLs for testing
AUTH_URLS = {
    'signup': f'{API_BASE_URL}{AUTH_ENDPOINTS["signup"]}',
    'login': f'{API_BASE_URL}{AUTH_ENDPOINTS["login"]}',
    'profile': f'{API_BASE_URL}{AUTH_ENDPOINTS["profile"]}',
    'protected': f'{API_BASE_URL}{AUTH_ENDPOINTS["protected"]}'
}
```

### 2. Environment Variables

Create a `.env` file with the following variables:

```env
# Flask Configuration
SECRET_KEY=your-super-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here

# API Configuration
API_BASE_URL=http://localhost:5000
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=True

# Database Configuration
DATABASE_URL=sqlite:///users.db
DATABASE_ECHO=False

# JWT Configuration
JWT_ACCESS_TOKEN_EXPIRES_HOURS=1

# Security Configuration
BCRYPT_ROUNDS=12
```

## Configuration Options

### API Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `API_BASE_URL` | `http://localhost:5000` | Base URL for the API |
| `API_VERSION` | `v1` | API version prefix |
| `FLASK_HOST` | `0.0.0.0` | Flask server host |
| `FLASK_PORT` | `5000` | Flask server port |
| `FLASK_DEBUG` | `True` | Enable debug mode |

### Database Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///users.db` | Database connection URL |
| `DATABASE_ECHO` | `False` | Enable SQL query logging |

### JWT Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `JWT_SECRET_KEY` | `jwt-secret-string` | Secret key for JWT tokens |
| `JWT_ACCESS_TOKEN_EXPIRES_HOURS` | `1` | Token expiration time in hours |

### Security Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `SECRET_KEY` | `your-secret-key-here` | Flask secret key |
| `BCRYPT_ROUNDS` | `12` | Bcrypt hashing rounds |

## Using Configuration in Code

### 1. Import Configuration

```python
from config import AUTH_URLS, FLASK_CONFIG, DATABASE_CONFIG
```

### 2. Use in Flask App

```python
from config import FLASK_CONFIG, DATABASE_CONFIG, JWT_CONFIG

app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_CONFIG['url']
app.config['JWT_SECRET_KEY'] = JWT_CONFIG['secret_key']
```

### 3. Use in Tests

```python
from config import AUTH_URLS

response = requests.post(AUTH_URLS['signup'], json=signup_data)
```

## Environment-Specific Configuration

### Development

```env
FLASK_DEBUG=True
DATABASE_URL=sqlite:///dev_users.db
API_BASE_URL=http://localhost:5000
```

### Testing

```env
FLASK_DEBUG=True
DATABASE_URL=sqlite:///test_users.db
API_BASE_URL=http://localhost:5001
FLASK_PORT=5001
```

### Production

```env
FLASK_DEBUG=False
DATABASE_URL=postgresql://user:pass@host/db
API_BASE_URL=https://yourdomain.com
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
```

## Database URLs

### SQLite (Default)

```env
DATABASE_URL=sqlite:///users.db
```

### PostgreSQL

```env
DATABASE_URL=postgresql://username:password@localhost/dbname
```

### MySQL

```env
DATABASE_URL=mysql://username:password@localhost/dbname
```

## Security Considerations

### 1. Secret Keys

- Use cryptographically secure random keys
- Different keys for different environments
- Rotate keys regularly

```python
import secrets
secret_key = secrets.token_hex(32)
```

### 2. Environment Variables

- Never commit `.env` files to version control
- Use different values for different environments
- Use secure key management in production

### 3. Database Security

- Use connection strings with SSL in production
- Limit database user privileges
- Regular security updates

## Configuration Validation

### 1. Required Variables

```python
required_vars = [
    'SECRET_KEY',
    'JWT_SECRET_KEY',
    'DATABASE_URL'
]

for var in required_vars:
    if not os.environ.get(var):
        raise ValueError(f"Required environment variable {var} not set")
```

### 2. Type Validation

```python
try:
    FLASK_PORT = int(os.environ.get('FLASK_PORT', 5000))
except ValueError:
    raise ValueError("FLASK_PORT must be an integer")
```

## Configuration Best Practices

### 1. Centralized Configuration

- Use a single `config.py` file
- Import configuration where needed
- Avoid hardcoding values

### 2. Environment Variables

- Use environment variables for sensitive data
- Provide sensible defaults
- Document all configuration options

### 3. Validation

- Validate configuration on startup
- Provide clear error messages
- Fail fast on invalid configuration

### 4. Documentation

- Document all configuration options
- Provide examples for different environments
- Keep documentation up to date

## Troubleshooting

### Common Issues

1. **Configuration Not Loading**
   - Check `.env` file location
   - Verify environment variable names
   - Check for typos in variable names

2. **Database Connection Issues**
   - Verify database URL format
   - Check database server status
   - Verify credentials

3. **JWT Token Issues**
   - Check JWT_SECRET_KEY is set
   - Verify token expiration settings
   - Check token format

### Debug Configuration

```python
import os
from config import *

print("API_BASE_URL:", API_BASE_URL)
print("FLASK_CONFIG:", FLASK_CONFIG)
print("DATABASE_CONFIG:", DATABASE_CONFIG)
print("JWT_CONFIG:", JWT_CONFIG)
```
