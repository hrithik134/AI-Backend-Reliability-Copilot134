"""
Static backend context for the DemoCorp SaaS Platform.

Phase 1.2 (DemoCorp Context Definition) requirements:
- Hardcoded schemas
- Sample API request/response contracts
- Optional seeded past change history

This module contains plain Python data structures only.
There is no runtime logic, validation, or framework integration.
"""

DEMO_CORP_CONTEXT = {
    "schemas": {
        "User": {
            "id": {
                "type": "string",
                "required": True,
                "description": "Unique identifier for the user",
            },
            "email": {
                "type": "string",
                "required": True,
                "description": "User email address",
            },
            "hashed_password": {
                "type": "string",
                "required": True,
                "description": "Password hash stored in the backend",
            },
            "role": {
                "type": "string",
                "required": True,
                "description": "User role, e.g. admin or standard",
            },
            "is_active": {
                "type": "boolean",
                "required": True,
                "description": "Whether the user account is active",
            },
            "created_at": {
                "type": "string",
                "required": True,
                "description": "ISO-8601 timestamp when the user was created",
            },
        },
        "AuthSession": {
            "session_id": {
                "type": "string",
                "required": True,
                "description": "Unique identifier for the auth session",
            },
            "user_id": {
                "type": "string",
                "required": True,
                "description": "Identifier of the user who owns the session",
            },
            "expires_at": {
                "type": "string",
                "required": True,
                "description": "ISO-8601 timestamp when the session expires",
            },
        },
        "Product": {
            "id": {
                "type": "string",
                "required": True,
                "description": "Unique identifier for the product",
            },
            "name": {
                "type": "string",
                "required": True,
                "description": "Human-readable product name",
            },
            "price": {
                "type": "number",
                "required": True,
                "description": "Product price as a numeric value",
            },
            "is_active": {
                "type": "boolean",
                "required": True,
                "description": "Whether the product is available for ordering",
            },
        },
        "Order": {
            "id": {
                "type": "string",
                "required": True,
                "description": "Unique identifier for the order",
            },
            "user_id": {
                "type": "string",
                "required": True,
                "description": "Identifier of the user who placed the order",
            },
            "product_id": {
                "type": "string",
                "required": True,
                "description": "Identifier of the product being ordered",
            },
            "status": {
                "type": "string",
                "required": True,
                "description": "Order status, e.g. pending or completed",
            },
            "created_at": {
                "type": "string",
                "required": True,
                "description": "ISO-8601 timestamp when the order was created",
            },
        },
    },
    "api_contracts": {
        "POST /auth/login": {
            "description": "Authenticate a user and start a session.",
            "request": {
                "fields": {
                    "email": {
                        "type": "string",
                        "required": True,
                        "description": "User email used for login",
                    },
                    "password": {
                        "type": "string",
                        "required": True,
                        "description": "Plain-text password provided by the user",
                    },
                }
            },
            "response": {
                "fields": {
                    "user": {
                        "type": "object",
                        "required": True,
                        "description": "Authenticated user object (User schema)",
                    },
                    "session": {
                        "type": "object",
                        "required": True,
                        "description": "Created auth session (AuthSession schema)",
                    },
                }
            },
        },
        "GET /users/{id}": {
            "description": "Fetch a single user by identifier.",
            "request": {
                "fields": {
                    "id": {
                        "type": "string",
                        "required": True,
                        "description": "Path parameter: user identifier",
                    }
                }
            },
            "response": {
                "fields": {
                    "user": {
                        "type": "object",
                        "required": True,
                        "description": "User object (User schema)",
                    }
                }
            },
        },
        "GET /products": {
            "description": "List active products.",
            "request": {
                "fields": {}
            },
            "response": {
                "fields": {
                    "products": {
                        "type": "object",
                        "required": True,
                        "description": "List of products (each uses Product schema)",
                    }
                }
            },
        },
        "POST /orders": {
            "description": "Create a new order for a product.",
            "request": {
                "fields": {
                    "user_id": {
                        "type": "string",
                        "required": True,
                        "description": "Identifier of the user placing the order",
                    },
                    "product_id": {
                        "type": "string",
                        "required": True,
                        "description": "Identifier of the product being ordered",
                    },
                }
            },
            "response": {
                "fields": {
                    "order": {
                        "type": "object",
                        "required": True,
                        "description": "Created order object (Order schema)",
                    }
                }
            },
        },
    },
    "past_changes": [
        "Added is_active field to User schema to control account status.",
        "Introduced Order status field to represent the order lifecycle.",
    ],
}

