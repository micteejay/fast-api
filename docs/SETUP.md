# Setup Guide

Complete setup instructions for the Flask Authentication API.

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)
- Git (optional, for version control)

## Installation

### 1. Clone or Download the Project

```bash
# If using Git
git clone <repository-url>
cd api

# Or download and extract the project files
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root:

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

# Optional: For PostgreSQL
# DATABASE_URL=postgresql://username:password@localhost/dbname
```

**Important:** Change the secret keys to secure random strings in production!

### 5. Run the Application

```bash
python app.py
```

The API will be available at: `http://localhost:5000`

## Database Setup

### SQLite (Default)

The application uses SQLite by default. The database file (`users.db`) will be created automatically when you first run the application.

### PostgreSQL (Optional)

For production use, consider PostgreSQL:

1. Install PostgreSQL
2. Create a database
3. Update the `DATABASE_URL` in your `.env` file:
   ```env
   DATABASE_URL=postgresql://username:password@localhost/dbname
   ```

## Testing the Setup

### 1. Test Signup

```bash
curl -X POST http://localhost:5000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "TestPassword123"
  }'
```

### 2. Test Login

```bash
curl -X POST http://localhost:5000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "TestPassword123"
  }'
```

### 3. Test Protected Route

Use the access token from the login response:

```bash
curl -X GET http://localhost:5000/api/v1/auth/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

## Development Setup

### 1. Enable Debug Mode

For development, you can enable debug mode by setting:

```python
app.run(debug=True)
```

### 2. Auto-reload

The Flask development server automatically reloads when code changes are detected.

### 3. Database Migrations

For production, consider using Flask-Migrate for database schema management:

```bash
pip install Flask-Migrate
```

## Production Deployment

### 1. Environment Variables

Set secure environment variables:

```bash
export SECRET_KEY="your-production-secret-key"
export JWT_SECRET_KEY="your-production-jwt-key"
export DATABASE_URL="postgresql://user:pass@host/db"
export API_BASE_URL="https://yourdomain.com"
export FLASK_HOST="0.0.0.0"
export FLASK_PORT="5000"
export FLASK_DEBUG="False"
```

### 2. Use Production WSGI Server

Instead of the Flask development server, use a production WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 3. Reverse Proxy

Use Nginx as a reverse proxy for better performance and security.

### 4. HTTPS

Enable HTTPS in production using SSL certificates.

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Change port in app.py
   app.run(port=5001)
   ```

2. **Database Connection Error**
   - Check database URL format
   - Ensure database server is running
   - Verify credentials

3. **Import Errors**
   - Ensure virtual environment is activated
   - Check Python path
   - Verify all dependencies are installed

4. **JWT Token Issues**
   - Check JWT_SECRET_KEY is set
   - Verify token format in Authorization header
   - Check token expiration

### Logs

Enable logging for debugging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Security Checklist

- [ ] Change default secret keys
- [ ] Use HTTPS in production
- [ ] Set up proper CORS origins
- [ ] Implement rate limiting
- [ ] Use environment variables for sensitive data
- [ ] Regular security updates
- [ ] Database backup strategy

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Check the security guide
4. Create an issue in the repository
