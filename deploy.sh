#!/bin/bash

# Deployment script for PythonAnywhere
# This script helps automate the deployment process

echo "🚀 Flask Authentication API - PythonAnywhere Deployment"
echo "======================================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    print_error "app.py not found. Please run this script from the project root directory."
    exit 1
fi

print_status "Project structure verified"

# Create virtual environment if it doesn't exist
if [ ! -d "flask_auth_env" ]; then
    print_status "Creating virtual environment..."
    python3.10 -m venv flask_auth_env
else
    print_status "Virtual environment already exists"
fi

# Activate virtual environment
print_status "Activating virtual environment..."
source flask_auth_env/bin/activate

# Install dependencies
print_status "Installing dependencies..."
pip install -r requirements_pythonanywhere.txt

# Check if PostgreSQL driver is needed
print_status "Checking database configuration..."
if grep -q "postgresql://" .env 2>/dev/null; then
    print_status "PostgreSQL detected, installing psycopg2-binary..."
    pip install psycopg2-binary
else
    print_status "Using SQLite, no additional drivers needed"
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    print_warning ".env file not found. Creating from template..."
    cp env.example .env
    print_warning "Please edit .env file with your production settings before continuing."
    print_warning "Especially update:"
    print_warning "  - SECRET_KEY"
    print_warning "  - JWT_SECRET_KEY"
    print_warning "  - API_BASE_URL (your PythonAnywhere domain)"
    print_warning "  - DATABASE_URL"
    echo ""
    read -p "Press Enter after updating .env file..."
fi

# Initialize database
print_status "Initializing database..."
python startup.py

# Check if wsgi.py exists
if [ ! -f "wsgi.py" ]; then
    print_error "wsgi.py not found. Please ensure it exists for PythonAnywhere deployment."
    exit 1
fi

print_status "wsgi.py found"

# Create logs directory
mkdir -p logs
print_status "Created logs directory"

# Set permissions
chmod 755 wsgi.py
chmod 755 startup.py
print_status "Set file permissions"

echo ""
echo "🎉 Deployment preparation completed!"
echo ""
echo "Next steps:"
echo "1. Upload your code to PythonAnywhere"
echo "2. Create a new web app in PythonAnywhere dashboard"
echo "3. Set the WSGI file to: /home/yourusername/your-project/wsgi.py"
echo "4. Configure your domain and SSL (optional)"
echo "5. Reload your web app"
echo ""
echo "For detailed instructions, see: docs/DEPLOYMENT.md"
echo ""
print_status "Ready for PythonAnywhere deployment!"
