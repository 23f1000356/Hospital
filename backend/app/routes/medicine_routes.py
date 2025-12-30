from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Medicine, User
from datetime import date, datetime, timedelta
from sqlalchemy import or_

bp = Blueprint('medicine', __name__, url_prefix='/api/medicine')

def get_user_role():
    """Helper function to get user role from JWT"""
    try:
        from flask_jwt_extended import get_jwt
        claims = get_jwt()
        user_role = claims.get('role')
        
        if not user_role:
            user_id = get_jwt_identity()
            user = User.query.get(int(user_id)) if user_id and user_id.isdigit() else None
            if user:
                user_role = user.role
        return user_role
    except Exception:
        return None

@bp.route('/', methods=['GET'])
@jwt_required()
def get_medicines():
    """Get all medicines with optional filtering"""
    try:
        category = request.args.get('category', '')
        status = request.args.get('status', '')
        search = request.args.get('search', '')
        
        query = Medicine.query
        
        # Filter by category
        if category and category != 'all':
            query = query.filter(Medicine.category.ilike(f'%{category}%'))
        
        # Filter by search term
        if search:
            query = query.filter(
                or_(
                    Medicine.name.ilike(f'%{search}%'),
                    Medicine.batch.ilike(f'%{search}%'),
                    Medicine.manufacturer.ilike(f'%{search}%')
                )
            )
        
        medicines = query.order_by(Medicine.name).all()
        
        # Calculate status for each medicine
        today = date.today()
        medicines_list = []
        for med in medicines:
            # Determine status based on stock and expiry
            status_value = 'available'
            if med.stock <= 0:
                status_value = 'out'
            elif med.stock < med.min_stock:
                status_value = 'low'
            
            # Check if expiring soon (within 30 days)
            if med.expiry_date:
                days_until_expiry = (med.expiry_date - today).days
                if 0 <= days_until_expiry <= 30:
                    status_value = 'expiring'
            
            # Apply status filter if provided
            if status and status != 'all-status':
                if status == 'available' and status_value != 'available':
                    continue
                elif status == 'low' and status_value != 'low':
                    continue
                elif status == 'out' and status_value != 'out':
                    continue
                elif status == 'expiring' and status_value != 'expiring':
                    continue
            
            medicines_list.append({
                'id': med.id,
                'name': med.name,
                'category': med.category or '',
                'batch': med.batch or '',
                'manufacturer': med.manufacturer or '',
                'stock': med.stock,
                'minStock': med.min_stock,
                'price': float(med.price) if med.price else 0.0,
                'expiry': med.expiry_date.isoformat() if med.expiry_date else None,
                'status': status_value,
                'created_at': med.created_at.isoformat() if med.created_at else None,
                'updated_at': med.updated_at.isoformat() if med.updated_at else None
            })
        
        return jsonify(medicines_list), 200
    except Exception as e:
        print(f"Error fetching medicines: {str(e)}")
        return jsonify({'error': f'Failed to fetch medicines: {str(e)}'}), 500

@bp.route('/stats', methods=['GET'])
@jwt_required()
def get_medicine_stats():
    """Get medicine statistics"""
    try:
        today = date.today()
        thirty_days_later = today + timedelta(days=30)
        
        all_medicines = Medicine.query.all()
        
        total_medicines = len(all_medicines)
        out_of_stock = 0
        low_stock = 0
        expiring_soon = 0
        
        for med in all_medicines:
            if med.stock <= 0:
                out_of_stock += 1
            elif med.stock < med.min_stock:
                low_stock += 1
            
            if med.expiry_date:
                if today <= med.expiry_date <= thirty_days_later:
                    expiring_soon += 1
        
        return jsonify({
            'total_medicines': total_medicines,
            'out_of_stock': out_of_stock,
            'low_stock': low_stock,
            'expiring_soon': expiring_soon
        }), 200
    except Exception as e:
        print(f"Error fetching medicine stats: {str(e)}")
        return jsonify({'error': f'Failed to fetch stats: {str(e)}'}), 500

@bp.route('/', methods=['POST'])
@jwt_required()
def add_medicine():
    """Add a new medicine"""
    try:
        user_role = get_user_role()
        # Only admin and doctor can add medicines
        if user_role not in ['admin', 'doctor']:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        
        # Validate required fields
        if not data.get('name'):
            return jsonify({'error': 'Medicine name is required'}), 400
        
        # Create new medicine
        medicine = Medicine(
            name=data.get('name').strip(),
            category=data.get('category', '').strip(),
            batch=data.get('batch', '').strip(),
            manufacturer=data.get('manufacturer', '').strip(),
            stock=int(data.get('stock', 0)) if data.get('stock') else 0,
            min_stock=int(data.get('minStock', 0)) if data.get('minStock') else 0,
            price=float(data.get('price', 0)) if data.get('price') else 0.0,
            expiry_date=datetime.strptime(data.get('expiry'), '%Y-%m-%d').date() if data.get('expiry') else None
        )
        
        db.session.add(medicine)
        db.session.commit()
        
        return jsonify({
            'message': 'Medicine added successfully',
            'medicine': {
                'id': medicine.id,
                'name': medicine.name,
                'category': medicine.category,
                'batch': medicine.batch,
                'manufacturer': medicine.manufacturer,
                'stock': medicine.stock,
                'minStock': medicine.min_stock,
                'price': float(medicine.price),
                'expiry': medicine.expiry_date.isoformat() if medicine.expiry_date else None
            }
        }), 201
    except ValueError as e:
        return jsonify({'error': f'Invalid data format: {str(e)}'}), 400
    except Exception as e:
        db.session.rollback()
        print(f"Error adding medicine: {str(e)}")
        return jsonify({'error': f'Failed to add medicine: {str(e)}'}), 500

@bp.route('/<int:medicine_id>', methods=['PUT'])
@jwt_required()
def update_medicine(medicine_id):
    """Update a medicine"""
    try:
        user_role = get_user_role()
        if user_role not in ['admin', 'doctor']:
            return jsonify({'error': 'Unauthorized'}), 403
        
        medicine = Medicine.query.get_or_404(medicine_id)
        data = request.get_json()
        
        if 'name' in data:
            medicine.name = data['name'].strip()
        if 'category' in data:
            medicine.category = data['category'].strip()
        if 'batch' in data:
            medicine.batch = data['batch'].strip()
        if 'manufacturer' in data:
            medicine.manufacturer = data['manufacturer'].strip()
        if 'stock' in data:
            medicine.stock = int(data['stock'])
        if 'minStock' in data:
            medicine.min_stock = int(data['minStock'])
        if 'price' in data:
            medicine.price = float(data['price'])
        if 'expiry' in data:
            medicine.expiry_date = datetime.strptime(data['expiry'], '%Y-%m-%d').date() if data['expiry'] else None
        
        medicine.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Medicine updated successfully',
            'medicine': {
                'id': medicine.id,
                'name': medicine.name,
                'category': medicine.category,
                'batch': medicine.batch,
                'manufacturer': medicine.manufacturer,
                'stock': medicine.stock,
                'minStock': medicine.min_stock,
                'price': float(medicine.price),
                'expiry': medicine.expiry_date.isoformat() if medicine.expiry_date else None
            }
        }), 200
    except ValueError as e:
        return jsonify({'error': f'Invalid data format: {str(e)}'}), 400
    except Exception as e:
        db.session.rollback()
        print(f"Error updating medicine: {str(e)}")
        return jsonify({'error': f'Failed to update medicine: {str(e)}'}), 500

@bp.route('/<int:medicine_id>', methods=['DELETE'])
@jwt_required()
def delete_medicine(medicine_id):
    """Delete a medicine"""
    try:
        user_role = get_user_role()
        if user_role not in ['admin', 'doctor']:
            return jsonify({'error': 'Unauthorized'}), 403
        
        medicine = Medicine.query.get_or_404(medicine_id)
        db.session.delete(medicine)
        db.session.commit()
        
        return jsonify({'message': 'Medicine deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        print(f"Error deleting medicine: {str(e)}")
        return jsonify({'error': f'Failed to delete medicine: {str(e)}'}), 500

