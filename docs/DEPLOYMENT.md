# Deployment Guide

Complete guide for deploying the Flask Authentication API to PythonAnywhere.

## PythonAnywhere Deployment

### 1. Account Setup

1. **Create PythonAnywhere Account**
   - Go to [pythonanywhere.com](https://www.pythonanywhere.com)
   - Sign up for a free account
   - Upgrade to a paid plan for custom domains and better performance

2. **Access the Console**
   - Log into your PythonAnywhere dashboard
   - Open a Bash console

### 2. Upload Your Code

#### Option A: Using Git (Recommended)

```bash
# Clone your repository
git clone https://github.com/yourusername/your-repo.git
cd your-repo

# Or if you have a private repo, use SSH
git clone git@github.com:yourusername/your-repo.git
cd your-repo
```

#### Option B: Manual Upload

1. **Zip your project** (excluding virtual environment and cache files)
2. **Upload via PythonAnywhere Files tab**
3. **Extract in your home directory**

### 3. Set Up Virtual Environment

```bash
# Create virtual environment
python3.10 -m venv flask_auth_env

# Activate virtual environment
source flask_auth_env/bin/activate

# Install dependencies
pip install -r requirements_pythonanywhere.txt

# If using PostgreSQL, install the driver
pip install psycopg2-binary
```

### 4. Configure Environment Variables

Create a `.env` file in your project directory:

```bash
# Create .env file
nano .env
```

Add the following content:

```env
# Flask Configuration
SECRET_KEY=your-super-secret-production-key-here
JWT_SECRET_KEY=your-jwt-secret-production-key-here

# API Configuration
API_BASE_URL=https://yourusername.pythonanywhere.com
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=False

# Database Configuration
DATABASE_URL=sqlite:///home/yourusername/your-project/users.db
DATABASE_ECHO=False

# JWT Configuration
JWT_ACCESS_TOKEN_EXPIRES_HOURS=24

# Security Configuration
BCRYPT_ROUNDS=12
```

### 5. Initialize Database

```bash
# Run the startup script
python startup.py
```

### 6. Configure Web App

1. **Go to Web tab** in PythonAnywhere dashboard
2. **Click "Add a new web app"**
3. **Choose Flask**
4. **Select Python version** (3.10 recommended)
5. **Set the path** to your project directory
6. **Set the WSGI file** to `/home/yourusername/your-project/wsgi.py`

### 7. Update WSGI Configuration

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

### 8. Set Up Static Files (Optional)

If you have static files, configure them in the Web tab:

- **URL**: `/static/`
- **Directory**: `/home/yourusername/your-project/static/`

### 9. Configure Domain (Optional)

For custom domains:

1. **Go to Web tab**
2. **Click "Add a new domain"**
3. **Enter your domain name**
4. **Update DNS settings** to point to PythonAnywhere

### 10. SSL Certificate (Optional)

For HTTPS:

1. **Go to Web tab**
2. **Click "Enable HTTPS"**
3. **Follow the instructions** to set up SSL

## Environment-Specific Configuration

### Development vs Production

```python
# In config.py
import os

# Detect environment
ENVIRONMENT = os.environ.get('ENVIRONMENT', 'development')

if ENVIRONMENT == 'production':
    # Production settings
    FLASK_CONFIG = {
        'host': '0.0.0.0',
        'port': 5000,
        'debug': False
    }
else:
    # Development settings
    FLASK_CONFIG = {
        'host': '127.0.0.1',
        'port': 5000,
        'debug': True
    }
```

## Database Options

### SQLite (Default)

```env
DATABASE_URL=sqlite:///home/yourusername/your-project/users.db
```

### PostgreSQL (Recommended for Production)

1. **Create PostgreSQL database** in PythonAnywhere
2. **Update DATABASE_URL**:

```env
DATABASE_URL=postgresql://username:password@hostname/database_name
```

### MySQL

1. **Create MySQL database** in PythonAnywhere
2. **Update DATABASE_URL**:

```env
DATABASE_URL=mysql://username:password@hostname/database_name
```

## Monitoring and Logs

### 1. View Logs

- **Error logs**: Web tab → Error log
- **Server logs**: Web tab → Server log
- **Application logs**: Add logging to your code

### 2. Add Logging

```python
import logging
from logging.handlers import RotatingFileHandler

def setup_logging(app):
    if not app.debug:
        file_handler = RotatingFileHandler('logs/app.log', maxBytes=10240, backupCount=10)
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)
        app.logger.setLevel(logging.INFO)
        app.logger.info('Application startup')
```

## Performance Optimization

### 1. Enable Gzip Compression

```python
from flask_compress import Compress

def create_app():
    app = Flask(__name__)
    Compress(app)
    # ... rest of your app setup
```

### 2. Database Connection Pooling

```python
# In config.py
DATABASE_CONFIG = {
    'url': os.environ.get('DATABASE_URL', 'sqlite:///users.db'),
    'echo': False,
    'pool_size': 10,
    'max_overflow': 20,
    'pool_pre_ping': True
}
```

### 3. Caching

```python
from flask_caching import Cache

cache = Cache()

def create_app():
    app = Flask(__name__)
    cache.init_app(app, config={'CACHE_TYPE': 'simple'})
    # ... rest of your app setup
```

## Security Considerations

### 1. Environment Variables

- **Never commit** `.env` files
- **Use strong secrets** in production
- **Rotate keys** regularly

### 2. HTTPS

- **Enable SSL** in PythonAnywhere
- **Force HTTPS** in your app:

```python
from flask_talisman import Talisman

def create_app():
    app = Flask(__name__)
    Talisman(app, force_https=True)
    # ... rest of your app setup
```

### 3. CORS Configuration

```python
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    
    # Production CORS
    CORS(app, origins=['https://yourdomain.com'])
    
    # ... rest of your app setup
```

## Troubleshooting

### Common Issues

1. **Import Errors**
   - Check Python path in WSGI file
   - Verify virtual environment activation
   - Check file permissions

2. **Database Issues**
   - Verify database URL
   - Check file permissions for SQLite
   - Ensure database exists

3. **Static Files Not Loading**
   - Check static file configuration
   - Verify file paths
   - Check permissions

4. **Environment Variables Not Loading**
   - Verify `.env` file location
   - Check variable names
   - Restart web app after changes

### Debug Mode

For debugging, temporarily enable debug mode:

```python
# In wsgi.py
application = create_app()
application.debug = True
```

## Maintenance

### 1. Regular Updates

```bash
# Update dependencies
pip install --upgrade -r requirements_production.txt

# Restart web app
# Go to Web tab → Reload
```

### 2. Database Backups

```bash
# SQLite backup
cp users.db users_backup_$(date +%Y%m%d).db

# PostgreSQL backup
pg_dump database_name > backup_$(date +%Y%m%d).sql
```

### 3. Log Rotation

```bash
# Rotate logs
logrotate /path/to/logrotate/config
```

## Scaling

### 1. Upgrade Plan

- **Free**: 1 web app, limited CPU seconds
- **Hacker**: $5/month, 1 web app, more CPU
- **Web Developer**: $10/month, 2 web apps, custom domains

### 2. Load Balancing

For high traffic, consider:
- **Multiple PythonAnywhere instances**
- **External load balancer**
- **Database optimization**
- **Caching strategies**

## Support

- **PythonAnywhere Documentation**: [help.pythonanywhere.com](https://help.pythonanywhere.com)
- **Flask Documentation**: [flask.palletsprojects.com](https://flask.palletsprojects.com)
- **Community Forums**: [www.pythonanywhere.com/forums](https://www.pythonanywhere.com/forums)
