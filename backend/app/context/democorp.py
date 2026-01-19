"""
DemoCorp SaaS Platform - Backend Schema Knowledge Base

This module contains hardcoded backend schemas, API contracts, and models
that represent the DemoCorp platform's current backend structure.
These schemas are used as context for the AI agent to analyze proposed changes.
"""

# DemoCorp Backend Schemas Knowledge Base
DEMOCORP_SCHEMAS = """
# DemoCorp SaaS Platform - Backend API Schemas

## Authentication Endpoints

### POST /api/auth/register
Creates a new user account.

**Request Body:**
{
  "email": string (required, email format, max 255 chars),
  "password": string (required, min 8 chars, must contain uppercase, lowercase, number),
  "firstName": string (required, max 100 chars),
  "lastName": string (required, max 100 chars)
}

**Response (201 Created):**
{
  "userId": string (UUID),
  "email": string,
  "firstName": string,
  "lastName": string,
  "createdAt": string (ISO 8601 datetime)
}

**Error Responses:**
- 400: Invalid input (email already exists, weak password, missing fields)
- 422: Validation error

### POST /api/auth/login
Authenticates a user and returns an access token.

**Request Body:**
{
  "email": string (required, email format),
  "password": string (required)
}

**Response (200 OK):**
{
  "accessToken": string (JWT, expires in 24 hours),
  "refreshToken": string (JWT, expires in 30 days),
  "user": {
    "userId": string (UUID),
    "email": string,
    "firstName": string,
    "lastName": string
  }
}

**Error Responses:**
- 401: Invalid credentials
- 422: Validation error

## User Management Endpoints

### GET /api/users/:userId
Retrieves user information by ID.

**Path Parameters:**
- userId: string (UUID, required)

**Headers:**
- Authorization: Bearer {accessToken} (required)

**Response (200 OK):**
{
  "userId": string (UUID),
  "email": string,
  "firstName": string,
  "lastName": string,
  "createdAt": string (ISO 8601 datetime),
  "lastLoginAt": string (ISO 8601 datetime, nullable),
  "isActive": boolean
}

**Error Responses:**
- 401: Unauthorized (missing/invalid token)
- 403: Forbidden (user can only access their own data unless admin)
- 404: User not found

### PUT /api/users/:userId
Updates user information.

**Path Parameters:**
- userId: string (UUID, required)

**Headers:**
- Authorization: Bearer {accessToken} (required)

**Request Body:**
{
  "firstName": string (optional, max 100 chars),
  "lastName": string (optional, max 100 chars),
  "email": string (optional, email format, must be unique)
}

**Response (200 OK):**
{
  "userId": string (UUID),
  "email": string,
  "firstName": string,
  "lastName": string,
  "updatedAt": string (ISO 8601 datetime)
}

**Error Responses:**
- 400: Invalid input (email already taken)
- 401: Unauthorized
- 403: Forbidden
- 404: User not found
- 422: Validation error

## Order Management Endpoints

### GET /api/orders
Retrieves a list of orders for the authenticated user.

**Query Parameters:**
- page: integer (optional, default: 1, min: 1)
- limit: integer (optional, default: 20, min: 1, max: 100)
- status: string (optional, one of: "pending", "processing", "shipped", "delivered", "cancelled")

**Headers:**
- Authorization: Bearer {accessToken} (required)

**Response (200 OK):**
{
  "orders": [
    {
      "orderId": string (UUID),
      "userId": string (UUID),
      "totalAmount": number (decimal, 2 decimal places, min: 0),
      "currency": string (ISO 4217, default: "USD"),
      "status": string (enum: "pending", "processing", "shipped", "delivered", "cancelled"),
      "items": [
        {
          "productId": string (UUID),
          "quantity": integer (min: 1),
          "price": number (decimal, 2 decimal places)
        }
      ],
      "createdAt": string (ISO 8601 datetime),
      "updatedAt": string (ISO 8601 datetime)
    }
  ],
  "pagination": {
    "page": integer,
    "limit": integer,
    "total": integer,
    "totalPages": integer
  }
}

**Error Responses:**
- 401: Unauthorized
- 422: Validation error

### POST /api/orders
Creates a new order.

**Headers:**
- Authorization: Bearer {accessToken} (required)

**Request Body:**
{
  "items": [
    {
      "productId": string (UUID, required),
      "quantity": integer (required, min: 1, max: 100)
    }
  ],
  "shippingAddress": {
    "street": string (required, max 255 chars),
    "city": string (required, max 100 chars),
    "state": string (required, max 100 chars),
    "zipCode": string (required, max 20 chars),
    "country": string (required, ISO 3166-1 alpha-2 code)
  }
}

**Response (201 Created):**
{
  "orderId": string (UUID),
  "userId": string (UUID),
  "totalAmount": number (decimal, 2 decimal places),
  "currency": string (default: "USD"),
  "status": string (default: "pending"),
  "items": [
    {
      "productId": string (UUID),
      "quantity": integer,
      "price": number (decimal, 2 decimal places),
      "productName": string
    }
  ],
  "shippingAddress": object,
  "createdAt": string (ISO 8601 datetime)
}

**Error Responses:**
- 400: Invalid input (product not found, insufficient stock, invalid address)
- 401: Unauthorized
- 422: Validation error

### GET /api/orders/:orderId
Retrieves a specific order by ID.

**Path Parameters:**
- orderId: string (UUID, required)

**Headers:**
- Authorization: Bearer {accessToken} (required)

**Response (200 OK):**
{
  "orderId": string (UUID),
  "userId": string (UUID),
  "totalAmount": number (decimal, 2 decimal places),
  "currency": string,
  "status": string,
  "items": [
    {
      "productId": string (UUID),
      "quantity": integer,
      "price": number (decimal, 2 decimal places),
      "productName": string
    }
  ],
  "shippingAddress": object,
  "createdAt": string (ISO 8601 datetime),
  "updatedAt": string (ISO 8601 datetime),
  "estimatedDeliveryDate": string (ISO 8601 date, nullable)
}

**Error Responses:**
- 401: Unauthorized
- 403: Forbidden (user can only access their own orders)
- 404: Order not found

## Product Catalog Endpoints

### GET /api/products
Retrieves a list of products.

**Query Parameters:**
- page: integer (optional, default: 1, min: 1)
- limit: integer (optional, default: 20, min: 1, max: 100)
- category: string (optional)
- search: string (optional, searches in name and description)
- minPrice: number (optional, decimal)
- maxPrice: number (optional, decimal)
- inStock: boolean (optional)

**Response (200 OK):**
{
  "products": [
    {
      "productId": string (UUID),
      "name": string (required, max 255 chars),
      "description": string (max 2000 chars),
      "price": number (decimal, 2 decimal places, min: 0),
      "currency": string (ISO 4217, default: "USD"),
      "category": string (max 100 chars),
      "stock": integer (min: 0),
      "sku": string (unique, max 50 chars),
      "imageUrl": string (URL, nullable),
      "createdAt": string (ISO 8601 datetime),
      "updatedAt": string (ISO 8601 datetime)
    }
  ],
  "pagination": {
    "page": integer,
    "limit": integer,
    "total": integer,
    "totalPages": integer
  }
}

**Error Responses:**
- 422: Validation error

### GET /api/products/:productId
Retrieves a specific product by ID.

**Path Parameters:**
- productId: string (UUID, required)

**Response (200 OK):**
{
  "productId": string (UUID),
  "name": string,
  "description": string,
  "price": number (decimal, 2 decimal places),
  "currency": string,
  "category": string,
  "stock": integer,
  "sku": string,
  "imageUrl": string (nullable),
  "specifications": object (nullable, additional product details),
  "createdAt": string (ISO 8601 datetime),
  "updatedAt": string (ISO 8601 datetime)
}

**Error Responses:**
- 404: Product not found

## Common Response Patterns

### Error Response Format
{
  "error": {
    "code": string (error code),
    "message": string (human-readable message),
    "details": object (optional, validation errors or additional context)
  }
}

### Authentication
- All protected endpoints require Bearer token in Authorization header
- Token expiration: 24 hours for access tokens
- Refresh tokens valid for 30 days
- Unauthorized requests return 401 status

### Validation Rules
- Email: Must be valid email format, max 255 characters
- Password: Min 8 characters, must contain uppercase, lowercase, and number
- UUID: Must be valid UUID v4 format
- Decimal amounts: 2 decimal places precision
- ISO dates: ISO 8601 format (YYYY-MM-DDTHH:mm:ssZ)
- Currency codes: ISO 4217 format (3-letter codes like USD, EUR)

### Data Types
- string: UTF-8 encoded text
- integer: Signed 32-bit integer
- number: Decimal/floating point (2 decimal places for currency)
- boolean: true/false
- object: JSON object
- array: JSON array

### Constraints
- User can only access/modify their own data (unless admin role)
- Orders can only be accessed by the user who created them
- Products are publicly readable but orders require authentication
- Stock quantities cannot be negative
- Order statuses follow a state machine: pending → processing → shipped → delivered
"""
