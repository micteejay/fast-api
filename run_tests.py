"""
Test runner for the Flask Authentication API.

This script installs dependencies and runs the API tests.
"""

import subprocess
import sys
import os
import time
import requests
from threading import Thread

def install_dependencies():
    """Install required dependencies."""
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        return False

def start_flask_app():
    """Start the Flask application in a separate thread."""
    def run_app():
        os.system("python app.py")
    
    thread = Thread(target=run_app, daemon=True)
    thread.start()
    return thread

def wait_for_server():
    """Wait for the Flask server to start."""
    from config import AUTH_URLS
    print("Waiting for server to start...")
    for i in range(30):  # Wait up to 30 seconds
        try:
            response = requests.get(AUTH_URLS['protected'], timeout=1)
            return True
        except requests.exceptions.RequestException:
            time.sleep(1)
            print(f"Waiting... ({i+1}/30)")
    
    return False

def run_tests():
    """Run the API tests."""
    print("Running API tests...")
    try:
        result = subprocess.run([sys.executable, "test_api.py"], 
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"Error running tests: {e}")
        return False

def main():
    """Main test runner."""
    print("Flask Authentication API Test Runner")
    print("=" * 40)
    
    # Install dependencies
    if not install_dependencies():
        return
    
    # Start Flask app
    print("\nStarting Flask application...")
    flask_thread = start_flask_app()
    
    # Wait for server
    if not wait_for_server():
        print("Server failed to start within 30 seconds")
        return
    
    print("Server is running!")
    
    # Run tests
    print("\n" + "=" * 40)
    success = run_tests()
    
    if success:
        print("\n✅ All tests completed successfully!")
    else:
        print("\n❌ Some tests failed")
    
    print("\nPress Ctrl+C to stop the server...")
    try:
        flask_thread.join()
    except KeyboardInterrupt:
        print("\nShutting down...")

if __name__ == "__main__":
    main()
