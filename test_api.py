"""
Simple test script for the Flask Authentication API.

This script demonstrates how to test the API endpoints
using the requests library.
"""

import requests
import json
from config import AUTH_URLS

def test_signup():
    """Test user signup endpoint."""
    print("Testing signup endpoint...")
    
    signup_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "TestPassword123"
    }
    
    response = requests.post(AUTH_URLS['signup'], json=signup_data)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return response.json() if response.status_code == 201 else None

def test_login():
    """Test user login endpoint."""
    print("\nTesting login endpoint...")
    
    login_data = {
        "username": "testuser",
        "password": "TestPassword123"
    }
    
    response = requests.post(AUTH_URLS['login'], json=login_data)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return response.json() if response.status_code == 200 else None

def test_protected_route(access_token):
    """Test protected route with JWT token."""
    print("\nTesting protected route...")
    
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    
    response = requests.get(AUTH_URLS['profile'], headers=headers)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def main():
    """Run all tests."""
    print("Flask Authentication API Test")
    print("=" * 40)
    
    # Test signup
    signup_result = test_signup()
    
    if signup_result:
        # Test login
        login_result = test_login()
        
        if login_result and 'access_token' in login_result:
            # Test protected route
            test_protected_route(login_result['access_token'])
        else:
            print("Login failed, skipping protected route test")
    else:
        print("Signup failed, skipping other tests")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API server.")
        print(f"Make sure the Flask app is running on {AUTH_URLS['signup'].replace('/api/v1/auth/signup', '')}")
    except Exception as e:
        print(f"Error: {e}")
