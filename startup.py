"""
Startup script for PythonAnywhere deployment.

This script initializes the database and performs any necessary
setup tasks when the application starts.
"""

import os
import sys
from app import create_app
from models.database import db

def initialize_database():
    """Initialize the database with tables."""
    app = create_app()
    
    with app.app_context():
        try:
            # Create all tables
            db.create_all()
            print("Database tables created successfully!")
            
            # You can add additional initialization here
            # For example, creating default admin user, etc.
            
        except Exception as e:
            print(f"Error initializing database: {e}")
            sys.exit(1)

def main():
    """Main startup function."""
    print("Starting Flask Authentication API...")
    
    # Initialize database
    initialize_database()
    
    print("Application startup completed successfully!")

if __name__ == "__main__":
    main()
