# Quick Deployment to PythonAnywhere

This guide will help you quickly deploy your Flask Authentication API to PythonAnywhere.

## Prerequisites

1. **PythonAnywhere Account**: Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)
2. **Git Repository**: Your code should be in a Git repository (GitHub, GitLab, etc.)

## Quick Start

### 1. Prepare Your Code

Run the deployment script to prepare your code:

```bash
# Windows
deploy.bat

# Linux/Mac
./deploy.sh
```

This will:
- Create a virtual environment
- Install dependencies
- Create a `.env` file from template
- Initialize the database

### 2. Upload to PythonAnywhere

#### Option A: Using Git (Recommended)

1. **Open PythonAnywhere Console**
2. **Clone your repository**:
   ```bash
   git clone https://github.com/yourusername/your-repo.git
   cd your-repo
   ```

#### Option B: Manual Upload

1. **Zip your project** (excluding `flask_auth_env`, `__pycache__`, `.git`)
2. **Upload via PythonAnywhere Files tab**
3. **Extract in your home directory**

### 3. Set Up Environment

1. **Open a Bash console** in PythonAnywhere
2. **Navigate to your project**:
   ```bash
   cd your-project
   ```

3. **Create virtual environment**:
   ```bash
   python3.10 -m venv flask_auth_env
   source flask_auth_env/bin/activate
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements_pythonanywhere.txt
   
   # If using PostgreSQL, install the driver
   pip install psycopg2-binary
   ```

5. **Configure environment variables**:
   ```bash
   nano .env
   ```
   
   Update the following:
   ```env
   ENVIRONMENT=production
   SECRET_KEY=your-super-secret-production-key
   JWT_SECRET_KEY=your-jwt-secret-production-key
   API_BASE_URL=https://yourusername.pythonanywhere.com
   DATABASE_URL=sqlite:///home/yourusername/your-project/users.db
   FLASK_DEBUG=False
   ```

6. **Initialize database**:
   ```bash
   python startup.py
   ```

### 4. Configure Web App

1. **Go to Web tab** in PythonAnywhere dashboard
2. **Click "Add a new web app"**
3. **Choose Flask**
4. **Select Python version** (3.10 recommended)
5. **Set the path** to your project directory
6. **Set the WSGI file** to `/home/yourusername/your-project/wsgi.py`

### 5. Update WSGI Configuration

In the Web tab, click on the WSGI file link and update it:

```python
import sys
import os

# Add the project directory to the Python path
project_dir = '/home/yourusername/your-project'
if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

# Import the Flask application
from app import create_app

# Create the application instance
application = create_app()
```

### 6. Reload Your Web App

Click the **"Reload"** button in the Web tab.

## Test Your Deployment

Your API will be available at:
- **Base URL**: `https://yourusername.pythonanywhere.com`
- **Signup**: `POST https://yourusername.pythonanywhere.com/api/v1/auth/signup`
- **Login**: `POST https://yourusername.pythonanywhere.com/api/v1/auth/login`

### Test with cURL

```bash
# Test signup
curl -X POST https://yourusername.pythonanywhere.com/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "TestPassword123"
  }'

# Test login
curl -X POST https://yourusername.pythonanywhere.com/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "TestPassword123"
  }'
```

## Troubleshooting

### Common Issues

1. **Import Errors**
   - Check Python path in WSGI file
   - Verify virtual environment activation
   - Check file permissions

2. **Database Issues**
   - Verify database URL path
   - Check file permissions for SQLite
   - Run `python startup.py` again

3. **Environment Variables**
   - Verify `.env` file location
   - Check variable names
   - Restart web app after changes

### Debug Mode

For debugging, temporarily enable debug mode in your `.env`:

```env
FLASK_DEBUG=True
```

Then reload your web app.

## Next Steps

1. **Enable HTTPS**: Go to Web tab → Enable HTTPS
2. **Custom Domain**: Add your domain in Web tab
3. **Monitor Logs**: Check Error log and Server log in Web tab
4. **Database Backup**: Set up regular backups

## Support

- **PythonAnywhere Help**: [help.pythonanywhere.com](https://help.pythonanywhere.com)
- **Detailed Guide**: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
- **API Documentation**: [docs/API.md](docs/API.md)

## Success! 🎉

Your Flask Authentication API is now live on PythonAnywhere!

**API Endpoints:**
- `POST /api/v1/auth/signup` - User registration
- `POST /api/v1/auth/login` - User authentication
- `GET /api/v1/auth/profile` - Get user profile (protected)
- `GET /api/v1/auth/protected` - Test protected route
