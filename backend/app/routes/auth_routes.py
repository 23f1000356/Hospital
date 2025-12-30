from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app import db
from app.models import User, Doctor, Patient

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email', '').strip() if data.get('email') else ''
    password = data.get('password', '').strip() if data.get('password') else ''

    print(f"========== LOGIN ATTEMPT ==========")
    print(f"Email: {email}")
    print(f"Password provided: {'Yes' if password else 'No'}")
    print(f"Password length: {len(password) if password else 0}")
    print(f"Full request data: {data}")

    if not email or not password:
        print(f"Missing email or password - Email: {bool(email)}, Password: {bool(password)}")
        return jsonify({'error': 'Email and password are required'}), 400

    # Query user and eager load doctor/patient relationship
    from sqlalchemy.orm import joinedload
    user = User.query.options(
        joinedload(User.doctor),
        joinedload(User.patient)
    ).filter_by(email=email).first()

    if not user:
        print(f"User not found with email: {email}")
        return jsonify({'error': 'Invalid credentials'}), 401
    
    print(f"User found: ID={user.id}, Role={user.role}, Active={user.is_active}")
    
    # Check password
    password_valid = user.check_password(password)
    print(f"Password check result: {password_valid}")
    
    if not password_valid:
        print(f"Password mismatch for user: {email}")
        return jsonify({'error': 'Invalid credentials'}), 401

    if not user.is_active:
        return jsonify({'error': 'Account is deactivated'}), 403

    # Use user ID as string for identity (JWT sub claim must be a string)
    # Store additional info in additional_claims
    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={'email': user.email, 'role': user.role}
    )

    user_data = {
        'id': user.id,
        'email': user.email,
        'role': user.role
    }

    # Load doctor/patient relationship if exists
    # Refresh the user object to ensure relationships are loaded
    db.session.refresh(user)
    
    if user.role == 'doctor':
        # Try to get doctor profile - check both relationship and direct query
        doctor = None
        if hasattr(user, 'doctor') and user.doctor:
            doctor = user.doctor
        else:
            # If relationship not loaded, query directly
            doctor = Doctor.query.filter_by(user_id=user.id).first()
            if doctor:
                # Refresh user to load relationship
                db.session.refresh(user)
                doctor = user.doctor if hasattr(user, 'doctor') and user.doctor else doctor
        
        if doctor:
            user_data['name'] = doctor.name
            user_data['doctor_id'] = doctor.id
            print(f"Doctor profile found: {doctor.name}, ID: {doctor.id}")
        else:
            # Doctor profile might not exist yet, but user exists
            user_data['name'] = f'Doctor {user.email.split("@")[0]}'
            print(f"Warning: Doctor profile not found for user {user.id}, but allowing login")
    elif user.role == 'patient':
        # Try to get patient profile - check both relationship and direct query
        patient = None
        if hasattr(user, 'patient') and user.patient:
            patient = user.patient
        else:
            # If relationship not loaded, query directly
            patient = Patient.query.filter_by(user_id=user.id).first()
            if patient:
                # Refresh user to load relationship
                db.session.refresh(user)
                patient = user.patient if hasattr(user, 'patient') and user.patient else patient
        
        if patient:
            user_data['name'] = patient.name
            user_data['patient_id'] = patient.id
            print(f"Patient profile found: {patient.name}, ID: {patient.id}")
        else:
            user_data['name'] = f'Patient {user.email.split("@")[0]}'
            print(f"Warning: Patient profile not found for user {user.id}, but allowing login")
    elif user.role == 'admin':
        user_data['name'] = 'Administrator'

    print(f"Login successful for user: {user_data}")
    return jsonify({
        'access_token': access_token,
        'user': user_data
    }), 200

@bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        
        # Validate request body
        if not data or not isinstance(data, dict):
            return jsonify({
                'status': 'error',
                'message': 'Invalid request body'
            }), 400
        
        # Required fields validation
        required_fields = ['email', 'password', 'name', 'role']
        missing_fields = [field for field in required_fields if not data.get(field)]
        
        if missing_fields:
            return jsonify({
                'status': 'error',
                'message': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400

        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        role = data.get('role', '').strip().lower()
        name = data.get('name', '').strip()
        phone = data.get('phone', '').strip() if data.get('phone') else None
        gender = data.get('gender', '').strip() if data.get('gender') else None

        # Validate name
        if not name or len(name) < 2:
            return jsonify({
                'status': 'error',
                'message': 'Name must be at least 2 characters long.'
            }), 400
        
        if len(name) > 100:
            return jsonify({
                'status': 'error',
                'message': 'Name must be less than 100 characters.'
            }), 400

        # Validate email format
        import re
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            return jsonify({
                'status': 'error',
                'message': 'Please provide a valid email address.'
            }), 400

        # Validate phone number (if provided)
        if phone:
            # Remove spaces, dashes, and parentheses
            cleaned_phone = re.sub(r'[\s\-\(\)]', '', phone)
            phone_pattern = r'^(\+?\d{1,3})?\d{10,15}$'
            if not re.match(phone_pattern, cleaned_phone):
                return jsonify({
                    'status': 'error',
                    'message': 'Please provide a valid phone number (10-15 digits).'
                }), 400

        # Validate gender (if provided)
        if gender and gender not in ['male', 'female', 'other']:
            return jsonify({
                'status': 'error',
                'message': 'Invalid gender. Must be male, female, or other.'
            }), 400

        # Validate role
        if role not in ['patient', 'doctor']:
            return jsonify({
                'status': 'error',
                'message': 'Invalid role. Only patient or doctor registration is allowed.'
            }), 400

        # Check password strength
        if len(password) < 8:
            return jsonify({
                'status': 'error',
                'message': 'Password must be at least 8 characters long.'
            }), 400
        
        # Check password contains at least one letter and one number
        has_letter = bool(re.search(r'[a-zA-Z]', password))
        has_number = bool(re.search(r'[0-9]', password))
        if not (has_letter and has_number):
            return jsonify({
                'status': 'error',
                'message': 'Password must contain at least one letter and one number.'
            }), 400

        # Check if user already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return jsonify({
                'status': 'error',
                'message': 'This email is already registered. Please use a different email or login.'
            }), 409

        # Create new user
        new_user = User(email=email, role=role, is_active=True)
        new_user.set_password(password)
        db.session.add(new_user)
        
        # Flush to get the new user ID
        db.session.flush()

        # Create user profile based on role
        user_data = {
            'id': new_user.id,
            'email': new_user.email,
            'role': new_user.role,
            'name': name
        }

        if role == 'patient':
            patient = Patient(
                user_id=new_user.id,
                name=name,
                age=data.get('age'),
                gender=data.get('gender'),
                contact=data.get('phone'),  # Match frontend field name
                address=data.get('address'),
                blood_group=data.get('blood_group'),
                allergies=data.get('allergies')
            )
            db.session.add(patient)
            user_data['patient_id'] = patient.id
            
        elif role == 'doctor':
            doctor = Doctor(
                user_id=new_user.id,
                name=name,
                specialization=data.get('specialization', 'General Medicine'),
                contact=data.get('phone'),  # Match frontend field name
                experience_years=int(data.get('experience_years', 0)),
                consultation_fee=float(data.get('consultation_fee', 0.0))
            )
            db.session.add(doctor)
            user_data['doctor_id'] = doctor.id

        # Commit all changes
        db.session.commit()

        # Generate access token
        # Use user ID as string for identity (JWT sub claim must be a string)
        access_token = create_access_token(
            identity=str(new_user.id),
            additional_claims={'email': new_user.email, 'role': new_user.role}
        )

        return jsonify({
            'status': 'success',
            'message': 'Registration successful',
            'access_token': access_token,
            'user': user_data
        }), 201

    except Exception as e:
        db.session.rollback()
        print(f"Registration error: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'An error occurred during registration. Please try again.'
        }), 500

@bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user():
    user_id = get_jwt_identity()  # Now returns string ID
    user = User.query.get(int(user_id))

    if not user:
        return jsonify({'error': 'User not found'}), 404

    user_data = {
        'id': user.id,
        'email': user.email,
        'role': user.role
    }

    if user.role == 'doctor' and user.doctor:
        user_data['name'] = user.doctor.name
        user_data['doctor_id'] = user.doctor.id
        user_data['specialization'] = user.doctor.specialization
    elif user.role == 'patient' and user.patient:
        user_data['name'] = user.patient.name
        user_data['patient_id'] = user.patient.id
    elif user.role == 'admin':
        user_data['name'] = 'Administrator'

    return jsonify(user_data), 200
