from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from database import init_db
from routes.menu_routes import menu_bp
from routes.order_routes import order_bp
from routes.auth_routes import auth_bp
import subprocess
import sys
import os
import threading
import time

app = Flask(__name__)
app.config.from_object(Config)

# Initialize JWT
jwt = JWTManager(app)

# JWT Error Handlers
@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
    return jsonify({
        'message': 'Token has expired',
        'error': 'token_expired'
    }), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):
    return jsonify({
        'message': 'Invalid token',
        'error': 'invalid_token',
        'details': str(error)
    }), 401

@jwt.unauthorized_loader
def missing_token_callback(error):
    return jsonify({
        'message': 'Authorization token is missing',
        'error': 'missing_token',
        'details': str(error)
    }), 401

@jwt.needs_fresh_token_loader
def token_not_fresh_callback(jwt_header, jwt_payload):
    return jsonify({
        'message': 'Token is not fresh',
        'error': 'token_not_fresh'
    }), 401

# Enable CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Register blueprints
app.register_blueprint(menu_bp)
app.register_blueprint(order_bp)
app.register_blueprint(auth_bp)

@app.route('/')
def index():
    return {'message': 'Restaurant API is running'}, 200

def run_frontend():
    """Run frontend development server"""
    frontend_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend')
    if os.path.exists(frontend_dir):
        original_dir = os.getcwd()
        os.chdir(frontend_dir)
        
        try:
            # Check if node_modules exists
            if not os.path.exists('node_modules'):
                print("\n[FRONTEND] Installing dependencies...")
                subprocess.run('npm install', shell=True, check=False)
            
            print("\n[FRONTEND] Starting frontend server...")
            print("[FRONTEND] Frontend akan berjalan di: http://localhost:3000\n")
            subprocess.run('npm run dev', shell=True, check=False)
        finally:
            os.chdir(original_dir)
    else:
        print("\n[WARNING] Frontend directory not found. Please run frontend manually.")

if __name__ == '__main__':
    # Initialize database on first run
    init_db()
    
    # Display startup information
    print("\n" + "="*60)
    print("   RESTAURANT MANAGEMENT SYSTEM")
    print("   JALANKAN BACKEND DAN FRONTEND")
    print("="*60)
    print("\n   Backend API: http://localhost:5000")
    print("   Frontend:    http://localhost:3000")
    print("\n" + "="*60)
    print("   CARA MENGGUNAKAN WEBSITE:")
    print("="*60)
    print("\n   1. Buka browser: http://localhost:3000")
    print("\n   2. Login dengan:")
    print("      Username: admin")
    print("      Password: admin123")
    print("\n" + "="*60)
    print("   Server sedang berjalan...")
    print("   Tekan CTRL+C untuk menghentikan semua server")
    print("="*60 + "\n")
    
    # Start frontend in a separate thread
    frontend_thread = threading.Thread(target=run_frontend, daemon=True)
    frontend_thread.start()
    
    # Give frontend a moment to start
    time.sleep(2)
    
    # Run Flask backend
    app.run(debug=True, host='0.0.0.0', port=5000)

