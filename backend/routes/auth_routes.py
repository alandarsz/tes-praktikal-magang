from flask import Blueprint, request, jsonify
from auth import verify_credentials
from flask_jwt_extended import create_access_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/api/auth/login', methods=['POST'])
def login():
    """Admin login endpoint with JWT token"""
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({
            'message': 'Username and password are required',
            'error': 'missing_credentials'
        }), 400
    
    user = verify_credentials(data['username'], data['password'])
    
    if user:
        # Create JWT access token
        access_token = create_access_token(identity=user['username'])
        return jsonify({
            'message': 'Login successful',
            'token': access_token,
            'user': user
        }), 200
    else:
        return jsonify({
            'message': 'Invalid username or password',
            'error': 'invalid_credentials'
        }), 401

