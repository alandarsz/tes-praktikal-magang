from flask import Blueprint, request, jsonify, send_from_directory, current_app
from werkzeug.utils import secure_filename
from database import get_db_connection
from auth import login_required
import os
from config import Config

menu_bp = Blueprint('menu', __name__)

# Configure upload folder
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@menu_bp.route('/api/menu', methods=['GET'])
def get_all_menu():
    """Get all menu items with optional search and pagination"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    cursor = connection.cursor(dictionary=True)
    
    try:
        search = request.args.get('search', '').strip()
        category = request.args.get('category', '').strip()
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 10))
        
        # If per_page is very large (>= 1000), treat it as "get all" to support grouping
        use_pagination = per_page < 1000
        offset = (page - 1) * per_page if use_pagination else 0
        
        # Build WHERE clause dynamically
        where_conditions = []
        params = []
        
        if search:
            where_conditions.append("(nama LIKE %s OR kategori LIKE %s)")
            params.extend([f'%{search}%', f'%{search}%'])
        
        if category:
            where_conditions.append("kategori = %s")
            params.append(category)
        
        where_clause = "WHERE " + " AND ".join(where_conditions) if where_conditions else ""
        
        # Build query - Sort by category first, then by created_at
        # Use CASE to ensure consistent category ordering (more compatible than FIELD)
        query = f"""
            SELECT * FROM menu 
            {where_clause}
            ORDER BY 
                CASE kategori
                    WHEN 'Makanan' THEN 1
                    WHEN 'Minuman' THEN 2
                    WHEN 'Dessert' THEN 3
                    WHEN 'Snack' THEN 4
                    ELSE 5
                END,
                kategori ASC, 
                created_at DESC
        """
        
        if use_pagination:
            query += " LIMIT %s OFFSET %s"
            params.extend([per_page, offset])
            cursor.execute(query, params)
        else:
            # Get all items when per_page is large
            cursor.execute(query, params)
        
        menu_items = cursor.fetchall()
        
        # Get total count with same conditions (without limit/offset)
        count_query = f"SELECT COUNT(*) as total FROM menu {where_clause}"
        # For count, we only need WHERE clause params, not limit/offset
        count_params = []
        if search:
            count_params.extend([f'%{search}%', f'%{search}%'])
        if category:
            count_params.append(category)
        
        if count_params:
            cursor.execute(count_query, count_params)
        else:
            cursor.execute(count_query)
        
        total = cursor.fetchone()['total']
        
        return jsonify({
            'data': menu_items,
            'total': total,
            'page': page,
            'per_page': per_page
        }), 200
        
    except Exception as e:
        return jsonify({'message': str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@menu_bp.route('/api/menu/<int:menu_id>', methods=['GET'])
def get_menu(menu_id):
    """Get single menu item by ID"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM menu WHERE id = %s", (menu_id,))
        menu_item = cursor.fetchone()
        
        if not menu_item:
            return jsonify({'message': 'Menu not found'}), 404
        
        return jsonify(menu_item), 200
        
    except ValueError as e:
        return jsonify({
            'message': 'Invalid request parameters',
            'error': 'invalid_parameters',
            'details': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'message': 'An error occurred while fetching menu',
            'error': 'server_error',
            'details': str(e) if current_app.debug else 'Internal server error'
        }), 500
    finally:
        cursor.close()
        connection.close()

@menu_bp.route('/api/menu', methods=['POST'])
@login_required
def create_menu():
    """Create new menu item"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    data = request.get_json()
    
    # Validation
    if not data:
        return jsonify({
            'message': 'Request body is required',
            'error': 'missing_body'
        }), 400
    
    required_fields = ['nama', 'deskripsi', 'harga', 'kategori']
    for field in required_fields:
        if field not in data or (isinstance(data[field], str) and data[field].strip() == ''):
            return jsonify({
                'message': f'{field.capitalize()} is required',
                'error': f'missing_{field}'
            }), 400
    
    try:
        harga = float(data['harga'])
        if harga < 0:
            return jsonify({
                'message': 'Price cannot be negative',
                'error': 'invalid_price'
            }), 400
    except (ValueError, TypeError):
        return jsonify({
            'message': 'Price must be a valid number',
            'error': 'invalid_price_format'
        }), 400
    
    cursor = connection.cursor()
    
    try:
        query = """
            INSERT INTO menu (nama, deskripsi, harga, kategori, gambar)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data['nama'],
            data['deskripsi'],
            data['harga'],
            data['kategori'],
            data.get('gambar', None)
        ))
        
        connection.commit()
        menu_id = cursor.lastrowid
        
        return jsonify({'message': 'Menu created successfully', 'id': menu_id}), 201
        
    except Exception as e:
        connection.rollback()
        return jsonify({
            'message': 'Failed to create menu item',
            'error': 'create_failed',
            'details': str(e) if current_app.debug else 'Internal server error'
        }), 500
    finally:
        cursor.close()
        connection.close()

@menu_bp.route('/api/menu/<int:menu_id>', methods=['PUT'])
@login_required
def update_menu(menu_id):
    """Update menu item"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    data = request.get_json()
    cursor = connection.cursor()
    
    try:
        # Check if menu exists
        cursor.execute("SELECT id FROM menu WHERE id = %s", (menu_id,))
        if not cursor.fetchone():
            return jsonify({'message': 'Menu not found'}), 404
        
        # Validation
        if 'harga' in data:
            try:
                harga = float(data['harga'])
                if harga < 0:
                    return jsonify({
                        'message': 'Price cannot be negative',
                        'error': 'invalid_price'
                    }), 400
            except (ValueError, TypeError):
                return jsonify({
                    'message': 'Price must be a valid number',
                    'error': 'invalid_price_format'
                }), 400
        
        # Build update query dynamically
        update_fields = []
        values = []
        
        allowed_fields = ['nama', 'deskripsi', 'harga', 'kategori', 'gambar']
        for field in allowed_fields:
            if field in data:
                update_fields.append(f"{field} = %s")
                values.append(data[field])
        
        if not update_fields:
            return jsonify({'message': 'No fields to update'}), 400
        
        values.append(menu_id)
        query = f"UPDATE menu SET {', '.join(update_fields)} WHERE id = %s"
        
        cursor.execute(query, values)
        connection.commit()
        
        return jsonify({'message': 'Menu updated successfully'}), 200
        
    except ValueError as e:
        return jsonify({
            'message': 'Invalid request parameters',
            'error': 'invalid_parameters',
            'details': str(e)
        }), 400
    except Exception as e:
        connection.rollback()
        return jsonify({
            'message': 'Failed to update menu item',
            'error': 'update_failed',
            'details': str(e) if current_app.debug else 'Internal server error'
        }), 500
    finally:
        cursor.close()
        connection.close()

@menu_bp.route('/api/menu/<int:menu_id>', methods=['DELETE'])
@login_required
def delete_menu(menu_id):
    """Delete menu item"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Check if menu exists
        cursor.execute("SELECT id FROM menu WHERE id = %s", (menu_id,))
        menu = cursor.fetchone()
        if not menu:
            return jsonify({
                'message': 'Menu not found',
                'error': 'menu_not_found'
            }), 404
        
        # Check if menu is used in any orders
        cursor.execute("SELECT COUNT(*) as count FROM orders WHERE menu_id = %s", (menu_id,))
        result = cursor.fetchone()
        order_count = result['count'] if result else 0
        
        if order_count > 0:
            # Delete related orders first (CASCADE should handle this, but we check anyway)
            cursor.execute("DELETE FROM orders WHERE menu_id = %s", (menu_id,))
        
        # Delete menu
        cursor.execute("DELETE FROM menu WHERE id = %s", (menu_id,))
        connection.commit()
        
        return jsonify({'message': 'Menu deleted successfully'}), 200
        
    except Exception as e:
        connection.rollback()
        error_str = str(e)
        
        # Check for foreign key constraint error
        if 'foreign key' in error_str.lower() or '1451' in error_str:
            return jsonify({
                'message': 'Cannot delete menu: There are orders associated with this menu',
                'error': 'foreign_key_constraint'
            }), 400
        
        return jsonify({
            'message': 'Failed to delete menu item',
            'error': 'delete_failed',
            'details': error_str if current_app.debug else 'Internal server error'
        }), 500
    finally:
        cursor.close()
        connection.close()

@menu_bp.route('/api/menu/upload', methods=['POST'])
@login_required
def upload_image():
    """Upload image file for menu"""
    try:
        # Debug: Check what files are in request
        print(f"Request files: {list(request.files.keys())}")
        print(f"Content-Type: {request.content_type}")
        print(f"Request method: {request.method}")
        
        if 'image' not in request.files:
            # Try to get any file
            if len(request.files) == 0:
                return jsonify({
                    'message': 'No file provided. Please select an image file.',
                    'error': 'missing_file',
                    'debug': f'Files in request: {list(request.files.keys())}'
                }), 400
            # If there's a file but not named 'image', use the first one
            file_key = list(request.files.keys())[0]
            file = request.files[file_key]
            print(f"Using file key: {file_key}")
        else:
            file = request.files['image']
        
        if not file:
            return jsonify({
                'message': 'No file selected',
                'error': 'empty_file'
            }), 400
    
        if file.filename == '':
            return jsonify({
                'message': 'No file selected',
                'error': 'empty_filename'
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'message': 'File type not allowed. Allowed types: png, jpg, jpeg, gif, webp',
                'error': 'invalid_file_type'
            }), 400
        
        print(f"File received: {file.filename}, Content-Type: {file.content_type}")
        
        # Secure filename and save
        filename = secure_filename(file.filename)
        if not filename:
            return jsonify({
                'message': 'Invalid filename',
                'error': 'invalid_filename'
            }), 400
        
        # Add timestamp to avoid conflicts
        import time
        timestamp = int(time.time())
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        # Ensure upload directory exists
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        print(f"Saving to: {filepath}")
        
        # Save file
        file.save(filepath)
        
        # Verify file was saved
        if not os.path.exists(filepath):
            return jsonify({
                'message': 'Failed to save file',
                'error': 'save_failed'
            }), 500
        
        file_size = os.path.getsize(filepath)
        print(f"File saved successfully. Size: {file_size} bytes")
        
        # Return URL path
        image_url = f"/api/menu/images/{filename}"
        return jsonify({
            'message': 'Image uploaded successfully',
            'url': image_url,
            'filename': filename
        }), 200
        
    except Exception as e:
        import traceback
        error_details = str(e)
        print(f"Upload error: {error_details}")
        if current_app.debug:
            print(traceback.format_exc())
            error_details += f"\n{traceback.format_exc()}"
        return jsonify({
            'message': f'Failed to upload image: {str(e)}',
            'error': 'upload_failed',
            'details': error_details if current_app.debug else 'Internal server error'
        }), 500

@menu_bp.route('/api/menu/images/<filename>', methods=['GET'])
def get_image(filename):
    """Serve uploaded images"""
    try:
        return send_from_directory(UPLOAD_FOLDER, filename)
    except Exception as e:
        return jsonify({
            'message': 'Image not found',
            'error': 'not_found'
        }), 404

