"""
WSGI entry point for PythonAnywhere deployment.

This file serves as the entry point for the Flask application
when deployed on PythonAnywhere or other WSGI-compatible servers.
"""

import sys
import os

# Add the project directory to the Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

# Import the Flask application
from app import create_app

# Create the application instance
application = create_app()

if __name__ == "__main__":
    application.run()
