from flask import Blueprint, request, jsonify, current_app
from database import get_db_connection
from auth import login_required

order_bp = Blueprint('order', __name__)

@order_bp.route('/api/orders', methods=['GET'])
@login_required
def get_all_orders():
    """Get all orders with optional status filter"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    cursor = connection.cursor(dictionary=True)
    
    try:
        status = request.args.get('status', '')
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 10))
        offset = (page - 1) * per_page
        
        if status:
            query = """
                SELECT o.*, m.nama as menu_nama, m.harga as menu_harga
                FROM orders o
                JOIN menu m ON o.menu_id = m.id
                WHERE o.status = %s
                ORDER BY o.created_at DESC
                LIMIT %s OFFSET %s
            """
            cursor.execute(query, (status, per_page, offset))
            orders = cursor.fetchall()
            cursor.execute("SELECT COUNT(*) as total FROM orders WHERE status = %s", (status,))
        else:
            query = """
                SELECT o.*, m.nama as menu_nama, m.harga as menu_harga
                FROM orders o
                JOIN menu m ON o.menu_id = m.id
                ORDER BY o.created_at DESC
                LIMIT %s OFFSET %s
            """
            cursor.execute(query, (per_page, offset))
            orders = cursor.fetchall()
            cursor.execute("SELECT COUNT(*) as total FROM orders")
        
        total = cursor.fetchone()['total']
        
        return jsonify({
            'data': orders,
            'total': total,
            'page': page,
            'per_page': per_page
        }), 200
        
    except Exception as e:
        return jsonify({'message': str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@order_bp.route('/api/orders/<int:order_id>', methods=['GET'])
@login_required
def get_order(order_id):
    """Get single order by ID"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    cursor = connection.cursor(dictionary=True)
    
    try:
        query = """
            SELECT o.*, m.nama as menu_nama, m.harga as menu_harga
            FROM orders o
            JOIN menu m ON o.menu_id = m.id
            WHERE o.id = %s
        """
        cursor.execute(query, (order_id,))
        order = cursor.fetchone()
        
        if not order:
            return jsonify({'message': 'Order not found'}), 404
        
        return jsonify(order), 200
        
    except Exception as e:
        return jsonify({'message': str(e)}), 500
    finally:
        cursor.close()
        connection.close()

@order_bp.route('/api/orders', methods=['POST'])
def create_order():
    """Create new order"""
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
    
    required_fields = ['customer_name', 'menu_id', 'quantity']
    for field in required_fields:
        if field not in data or (isinstance(data[field], str) and data[field].strip() == ''):
            return jsonify({
                'message': f'{field.replace("_", " ").title()} is required',
                'error': f'missing_{field}'
            }), 400
    
    try:
        quantity = int(data['quantity'])
        if quantity <= 0:
            return jsonify({
                'message': 'Quantity must be greater than 0',
                'error': 'invalid_quantity'
            }), 400
    except (ValueError, TypeError):
        return jsonify({
            'message': 'Quantity must be a valid number',
            'error': 'invalid_quantity_format'
        }), 400
    
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Get menu price
        cursor.execute("SELECT harga FROM menu WHERE id = %s", (data['menu_id'],))
        menu = cursor.fetchone()
        
        if not menu:
            return jsonify({'message': 'Menu not found'}), 404
        
        total_price = float(menu['harga']) * quantity
        
        # Insert order
        query = """
            INSERT INTO orders (customer_name, menu_id, quantity, total_price, status)
            VALUES (%s, %s, %s, %s, 'pending')
        """
        cursor.execute(query, (
            data['customer_name'],
            data['menu_id'],
            quantity,
            total_price
        ))
        
        connection.commit()
        order_id = cursor.lastrowid
        
        return jsonify({'message': 'Order created successfully', 'id': order_id}), 201
        
    except ValueError as e:
        return jsonify({
            'message': 'Invalid request parameters',
            'error': 'invalid_parameters',
            'details': str(e)
        }), 400
    except Exception as e:
        connection.rollback()
        return jsonify({
            'message': 'Failed to create order',
            'error': 'create_failed',
            'details': str(e) if current_app.debug else 'Internal server error'
        }), 500
    finally:
        cursor.close()
        connection.close()

@order_bp.route('/api/orders/<int:order_id>', methods=['PUT'])
@login_required
def update_order(order_id):
    """Update order status"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    data = request.get_json()
    cursor = connection.cursor()
    
    try:
        # Check if order exists
        cursor.execute("SELECT id FROM orders WHERE id = %s", (order_id,))
        if not cursor.fetchone():
            return jsonify({'message': 'Order not found'}), 404
        
        # Validation
        if not data:
            return jsonify({
                'message': 'Request body is required',
                'error': 'missing_body'
            }), 400
        
        if 'status' in data:
            if data['status'] not in ['pending', 'selesai']:
                return jsonify({
                    'message': 'Status must be "pending" or "selesai"',
                    'error': 'invalid_status',
                    'allowed_values': ['pending', 'selesai']
                }), 400
            
            cursor.execute("UPDATE orders SET status = %s WHERE id = %s", 
                         (data['status'], order_id))
        else:
            return jsonify({
                'message': 'Status field is required',
                'error': 'missing_status'
            }), 400
        
        connection.commit()
        
        return jsonify({'message': 'Order updated successfully'}), 200
        
    except ValueError as e:
        return jsonify({
            'message': 'Invalid request parameters',
            'error': 'invalid_parameters',
            'details': str(e)
        }), 400
    except Exception as e:
        connection.rollback()
        return jsonify({
            'message': 'Failed to update order',
            'error': 'update_failed',
            'details': str(e) if current_app.debug else 'Internal server error'
        }), 500
    finally:
        cursor.close()
        connection.close()

@order_bp.route('/api/orders/<int:order_id>', methods=['DELETE'])
@login_required
def delete_order(order_id):
    """Delete order"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'message': 'Database connection error'}), 500
    
    cursor = connection.cursor()
    
    try:
        cursor.execute("SELECT id FROM orders WHERE id = %s", (order_id,))
        if not cursor.fetchone():
            return jsonify({'message': 'Order not found'}), 404
        
        cursor.execute("DELETE FROM orders WHERE id = %s", (order_id,))
        connection.commit()
        
        return jsonify({'message': 'Order deleted successfully'}), 200
        
    except Exception as e:
        connection.rollback()
        return jsonify({
            'message': 'Failed to delete order',
            'error': 'delete_failed',
            'details': str(e) if current_app.debug else 'Internal server error'
        }), 500
    finally:
        cursor.close()
        connection.close()

