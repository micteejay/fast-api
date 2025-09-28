"""
Configuration settings for the Flask Authentication API.

This module contains all configuration constants and settings
used throughout the application.
"""

import os

# Detect environment
ENVIRONMENT = os.environ.get('ENVIRONMENT', 'development')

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

# Flask Configuration
FLASK_CONFIG = {
    'host': os.environ.get('FLASK_HOST', '0.0.0.0'),
    'port': int(os.environ.get('FLASK_PORT', 5000)),
    'debug': os.environ.get('FLASK_DEBUG', 'True').lower() == 'true' if ENVIRONMENT == 'development' else False
}

# Database Configuration
DATABASE_CONFIG = {
    'url': os.environ.get('DATABASE_URL', 'sqlite:///users.db'),
    'echo': os.environ.get('DATABASE_ECHO', 'False').lower() == 'true',
    'pool_size': int(os.environ.get('DATABASE_POOL_SIZE', 10)),
    'max_overflow': int(os.environ.get('DATABASE_MAX_OVERFLOW', 20)),
    'pool_pre_ping': os.environ.get('DATABASE_POOL_PRE_PING', 'True').lower() == 'true'
}

# JWT Configuration
JWT_CONFIG = {
    'secret_key': os.environ.get('JWT_SECRET_KEY', 'jwt-secret-string'),
    'access_token_expires': int(os.environ.get('JWT_ACCESS_TOKEN_EXPIRES_HOURS', 1))
}

# Security Configuration
SECURITY_CONFIG = {
    'secret_key': os.environ.get('SECRET_KEY', 'your-secret-key-here'),
    'bcrypt_rounds': int(os.environ.get('BCRYPT_ROUNDS', 12))
}
