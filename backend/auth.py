from flask import request, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from database import get_db_connection
from functools import wraps
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, verify_jwt_in_request

def verify_credentials(username, password):
    """Verify user credentials"""
    connection = get_db_connection()
    if not connection:
        return None
    
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        
        if user and check_password_hash(user['password'], password):
            return {'id': user['id'], 'username': user['username']}
        return None
    except Exception as e:
        print(f"Error verifying credentials: {e}")
        return None
    finally:
        cursor.close()
        connection.close()

def login_required(f):
    """Decorator to require authentication using JWT"""
    @wraps(f)
    @jwt_required()
    def decorated_function(*args, **kwargs):
        # If we reach here, JWT is valid (handled by @jwt_required())
        # Just verify we have an identity
        current_user = get_jwt_identity()
        if not current_user:
            return jsonify({
                'message': 'Unauthorized',
                'error': 'invalid_token'
            }), 401
        return f(*args, **kwargs)
    return decorated_function

