@echo off
REM Deployment script for PythonAnywhere (Windows)
REM This script helps automate the deployment process

echo 🚀 Flask Authentication API - PythonAnywhere Deployment
echo ======================================================

REM Check if we're in the right directory
if not exist "app.py" (
    echo ✗ app.py not found. Please run this script from the project root directory.
    pause
    exit /b 1
)

echo ✓ Project structure verified

REM Create virtual environment if it doesn't exist
if not exist "flask_auth_env" (
    echo ✓ Creating virtual environment...
    python -m venv flask_auth_env
) else (
    echo ✓ Virtual environment already exists
)

REM Activate virtual environment
echo ✓ Activating virtual environment...
call flask_auth_env\Scripts\activate.bat

REM Install dependencies
echo ✓ Installing dependencies...
pip install -r requirements_pythonanywhere.txt

REM Check if PostgreSQL driver is needed
echo.
echo Checking database configuration...
findstr /C:"postgresql://" .env >nul 2>&1
if %errorlevel% == 0 (
    echo ✓ PostgreSQL detected, installing psycopg2-binary...
    pip install psycopg2-binary
) else (
    echo ✓ Using SQLite, no additional drivers needed
)

REM Check if .env file exists
if not exist ".env" (
    echo ⚠ .env file not found. Creating from template...
    copy env.example .env
    echo ⚠ Please edit .env file with your production settings before continuing.
    echo ⚠ Especially update:
    echo ⚠   - SECRET_KEY
    echo ⚠   - JWT_SECRET_KEY
    echo ⚠   - API_BASE_URL (your PythonAnywhere domain)
    echo ⚠   - DATABASE_URL
    echo.
    pause
)

REM Initialize database
echo ✓ Initializing database...
python startup.py

REM Check if wsgi.py exists
if not exist "wsgi.py" (
    echo ✗ wsgi.py not found. Please ensure it exists for PythonAnywhere deployment.
    pause
    exit /b 1
)

echo ✓ wsgi.py found

REM Create logs directory
if not exist "logs" mkdir logs
echo ✓ Created logs directory

echo.
echo 🎉 Deployment preparation completed!
echo.
echo Next steps:
echo 1. Upload your code to PythonAnywhere
echo 2. Create a new web app in PythonAnywhere dashboard
echo 3. Set the WSGI file to: /home/yourusername/your-project/wsgi.py
echo 4. Configure your domain and SSL (optional)
echo 5. Reload your web app
echo.
echo For detailed instructions, see: docs/DEPLOYMENT.md
echo.
echo ✓ Ready for PythonAnywhere deployment!
pause
