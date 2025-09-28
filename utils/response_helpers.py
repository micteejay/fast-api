"""
Response helper utilities for consistent API responses.

This module provides helper functions for creating standardized
JSON responses across the Flask API.
"""

from flask import jsonify
from typing import Any, Dict, Optional

def success_response(message: str, data: Optional[Dict[str, Any]] = None, status_code: int = 200) -> tuple:
    """
    Create a standardized success response.
    
    Args:
        message (str): Success message
        data (Optional[Dict]): Additional data to include
        status_code (int): HTTP status code
        
    Returns:
        tuple: (jsonify response, status_code)
        
    Example:
        >>> success_response("User created", {"user_id": 1}, 201)
        (jsonify response, 201)
    """
    response = {
        'success': True,
        'message': message
    }
    
    if data:
        response.update(data)
    
    return jsonify(response), status_code

def error_response(message: str, status_code: int = 400, details: Optional[Dict[str, Any]] = None) -> tuple:
    """
    Create a standardized error response.
    
    Args:
        message (str): Error message
        status_code (int): HTTP status code
        details (Optional[Dict]): Additional error details
        
    Returns:
        tuple: (jsonify response, status_code)
        
    Example:
        >>> error_response("Invalid credentials", 401)
        (jsonify response, 401)
    """
    response = {
        'success': False,
        'error': message
    }
    
    if details:
        response['details'] = details
    
    return jsonify(response), status_code

def validation_error_response(errors: Dict[str, str]) -> tuple:
    """
    Create a standardized validation error response.
    
    Args:
        errors (Dict[str, str]): Field-specific error messages
        
    Returns:
        tuple: (jsonify response, 400)
        
    Example:
        >>> validation_error_response({"email": "Invalid email format"})
        (jsonify response, 400)
    """
    return jsonify({
        'success': False,
        'error': 'Validation failed',
        'validation_errors': errors
    }), 400

def not_found_response(resource: str = "Resource") -> tuple:
    """
    Create a standardized not found response.
    
    Args:
        resource (str): Name of the resource that was not found
        
    Returns:
        tuple: (jsonify response, 404)
    """
    return error_response(f"{resource} not found", 404)

def unauthorized_response(message: str = "Unauthorized access") -> tuple:
    """
    Create a standardized unauthorized response.
    
    Args:
        message (str): Unauthorized message
        
    Returns:
        tuple: (jsonify response, 401)
    """
    return error_response(message, 401)

def forbidden_response(message: str = "Access forbidden") -> tuple:
    """
    Create a standardized forbidden response.
    
    Args:
        message (str): Forbidden message
        
    Returns:
        tuple: (jsonify response, 403)
    """
    return error_response(message, 403)

def server_error_response(message: str = "Internal server error") -> tuple:
    """
    Create a standardized server error response.
    
    Args:
        message (str): Server error message
        
    Returns:
        tuple: (jsonify response, 500)
    """
    return error_response(message, 500)
