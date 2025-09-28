# API Documentation

Complete documentation for the Flask Authentication API endpoints.

## Base URL

```
http://localhost:5000
```

**Note:** The base URL can be configured using the `API_BASE_URL` environment variable.

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Endpoints

### 1. User Signup

**Endpoint:** `POST /api/v1/auth/signup`

**Description:** Register a new user account.

**Request Body:**
```json
{
  "username": "string",
  "email": "string", 
  "password": "string"
}
```

**Validation Rules:**
- Username: 3-20 characters, alphanumeric and underscores only, must start with letter
- Email: Valid email format
- Password: Minimum 8 characters, must contain uppercase, lowercase, and digit

**Success Response (201):**
```json
{
  "message": "User created successfully",
  "user": {
    "id": 1,
    "username": "testuser",
    "email": "test@example.com",
    "created_at": "2024-01-01T00:00:00",
    "is_active": true
  },
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Error Responses:**
- `400` - Validation errors
- `409` - Username or email already exists
- `500` - Internal server error

**Example cURL:**
```bash
curl -X POST http://localhost:5000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePass123"
  }'
```

### 2. User Login

**Endpoint:** `POST /api/v1/auth/login`

**Description:** Authenticate user and receive JWT token.

**Request Body:**
```json
{
  "username": "string",
  "password": "string"
}
```

**Note:** Username can be either username or email address.

**Success Response (200):**
```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "created_at": "2024-01-01T00:00:00",
    "is_active": true
  },
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Error Responses:**
- `400` - Missing credentials
- `401` - Invalid credentials or inactive account
- `500` - Internal server error

**Example cURL:**
```bash
curl -X POST http://localhost:5000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "SecurePass123"
  }'
```

### 3. Get User Profile

**Endpoint:** `GET /api/v1/auth/profile`

**Description:** Get current user's profile information.

**Authentication:** Required (JWT token)

**Success Response (200):**
```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "created_at": "2024-01-01T00:00:00",
    "is_active": true
  }
}
```

**Error Responses:**
- `401` - Unauthorized (invalid or missing token)
- `404` - User not found
- `500` - Internal server error

**Example cURL:**
```bash
curl -X GET http://localhost:5000/api/v1/auth/profile \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

### 4. Protected Route Test

**Endpoint:** `GET /api/v1/auth/protected`

**Description:** Test endpoint to verify JWT authentication is working.

**Authentication:** Required (JWT token)

**Success Response (200):**
```json
{
  "message": "This is a protected route",
  "user_id": 1
}
```

**Error Responses:**
- `401` - Unauthorized (invalid or missing token)
- `500` - Internal server error

**Example cURL:**
```bash
curl -X GET http://localhost:5000/api/v1/auth/protected \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

## Error Response Format

All error responses follow this format:

```json
{
  "success": false,
  "error": "Error message description"
}
```

For validation errors:
```json
{
  "success": false,
  "error": "Validation failed",
  "validation_errors": {
    "field_name": "Specific error message"
  }
}
```

## Status Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `409` - Conflict
- `500` - Internal Server Error

## Rate Limiting

Currently no rate limiting is implemented. Consider adding rate limiting for production use.

## CORS

CORS is enabled for all origins. Configure specific origins for production.

## Testing

Use the provided cURL examples or tools like Postman to test the API endpoints.
