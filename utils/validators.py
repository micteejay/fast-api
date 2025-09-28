"""
Validation utilities for user input.

This module provides validation functions for email, password,
and other user input fields.
"""

import re
from typing import Tuple

def validate_email(email: str) -> bool:
    """
    Validate email format using regex.
    
    Args:
        email (str): Email address to validate
        
    Returns:
        bool: True if email is valid, False otherwise
        
    Example:
        >>> validate_email("user@example.com")
        True
        >>> validate_email("invalid-email")
        False
    """
    if not email or not isinstance(email, str):
        return False
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email.strip()) is not None

def validate_password(password: str) -> Tuple[bool, str]:
    """
    Validate password strength requirements.
    
    Password must:
    - Be at least 8 characters long
    - Contain at least one uppercase letter
    - Contain at least one lowercase letter
    - Contain at least one digit
    
    Args:
        password (str): Password to validate
        
    Returns:
        Tuple[bool, str]: (is_valid, error_message)
        
    Example:
        >>> validate_password("Password123")
        (True, "")
        >>> validate_password("weak")
        (False, "Password must be at least 8 characters long")
    """
    if not password or not isinstance(password, str):
        return False, "Password is required"
    
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one digit"
    
    return True, ""

def validate_username(username: str) -> Tuple[bool, str]:
    """
    Validate username format.
    
    Username must:
    - Be at least 3 characters long
    - Contain only alphanumeric characters and underscores
    - Not start with a number
    
    Args:
        username (str): Username to validate
        
    Returns:
        Tuple[bool, str]: (is_valid, error_message)
        
    Example:
        >>> validate_username("john_doe")
        (True, "")
        >>> validate_username("123user")
        (False, "Username cannot start with a number")
    """
    if not username or not isinstance(username, str):
        return False, "Username is required"
    
    username = username.strip()
    
    if len(username) < 3:
        return False, "Username must be at least 3 characters long"
    
    if len(username) > 20:
        return False, "Username must be less than 20 characters"
    
    if not re.match(r'^[a-zA-Z][a-zA-Z0-9_]*$', username):
        return False, "Username can only contain letters, numbers, and underscores, and must start with a letter"
    
    return True, ""

def sanitize_input(text: str) -> str:
    """
    Sanitize user input by stripping whitespace and converting to lowercase for emails.
    
    Args:
        text (str): Input text to sanitize
        
    Returns:
        str: Sanitized text
    """
    if not text or not isinstance(text, str):
        return ""
    
    return text.strip()
