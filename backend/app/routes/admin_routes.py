
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db, cache
from app.models import User, Doctor, Patient, Appointment, Treatment, DoctorAvailability
from datetime import date, time, timedelta

bp = Blueprint('admin', __name__, url_prefix='/api/admin')

def admin_required(fn):
    @jwt_required()
    def wrapper(*args, **kwargs):
        try:
            from flask_jwt_extended import get_jwt
            from flask import request
            
            # Debug: Log authorization header 
            auth_header = request.headers.get('Authorization', '')
            print(f"========== ADMIN AUTH CHECK ==========")
            print(f"Route: {request.path}")
            print(f"Authorization header present: {bool(auth_header)}")
            print(f"Authorization header: {auth_header[:50]}..." if len(auth_header) > 50 else f"Authorization header: {auth_header}")
            
            # Get the user ID from identity (now a string)
            user_id = get_jwt_identity()
            print(f"User ID from JWT: {user_id}")
            
            # Get additional claims (role, email)
            claims = get_jwt()
            user_role = claims.get('role')
            print(f"User role from claims: {user_role}")
            
            if not user_role:
                # Fallback: look up user from database
                from app.models import User
                user = User.query.get(int(user_id)) if user_id and user_id.isdigit() else None
                if not user:
                    print(f"User not found in database for ID: {user_id}")
                    return jsonify({'error': 'User not found'}), 401
                user_role = user.role
                print(f"User role from database: {user_role}")
            
            if user_role != 'admin':
                print(f"Access denied: User role '{user_role}' is not 'admin'")
                return jsonify({'error': 'Admin access required'}), 403
            
            print(f"Admin access granted for user: {user_id}")
            return fn(*args, **kwargs)
        except Exception as e:
            print(f"Error in admin_required decorator: {str(e)}")
            import traceback
            traceback.print_exc()
            return jsonify({'error': f'Authentication error: {str(e)}'}), 401
    wrapper.__name__ = fn.__name__
    return wrapper

@bp.route('/dashboard', methods=['GET'])
@admin_required
def get_dashboard_stats():
    total_doctors = Doctor.query.count()
    total_patients = Patient.query.count()
    total_appointments = Appointment.query.count()
    upcoming_appointments = Appointment.query.filter(Appointment.status == 'booked').count()
    completed_appointments = Appointment.query.filter(Appointment.status == 'completed').count()
    cancelled_appointments = Appointment.query.filter(Appointment.status == 'cancelled').count()

    # Get appointments by specialization
    from sqlalchemy import func
    appointments_by_spec = db.session.query(
        Doctor.specialization, func.count(Appointment.id)
    ).join(Appointment).group_by(Doctor.specialization).all()
    
    # Get all unique specializations from doctors (to include departments with 0 appointments)
    all_specializations = db.session.query(Doctor.specialization).distinct().all()
    all_specs = [spec[0] for spec in all_specializations if spec[0]]
    
    # Create a dictionary of appointment counts by specialization
    spec_counts = {spec: count for spec, count in appointments_by_spec}
    
    # Build complete list with all specializations (including those with 0 appointments)
    complete_appointments_by_spec = [
        {'specialization': spec, 'count': spec_counts.get(spec, 0)}
        for spec in all_specs
    ]
    
    # Sort by count descending
    complete_appointments_by_spec.sort(key=lambda x: x['count'], reverse=True)

    # Get appointments by doctor (for chart)
    appointments_by_doctor = db.session.query(
        Doctor.id,
        Doctor.name,
        func.count(Appointment.id).label('appointment_count')
    ).outerjoin(Appointment).group_by(Doctor.id, Doctor.name).order_by(
        func.count(Appointment.id).desc()
    ).all()

    return jsonify({
        'total_doctors': total_doctors,
        'total_patients': total_patients,
        'total_appointments': total_appointments,
        'upcoming_appointments': upcoming_appointments,
        'completed_appointments': completed_appointments,
        'cancelled_appointments': cancelled_appointments,
        'appointments_by_specialization': complete_appointments_by_spec,
        'appointments_by_doctor': [{'doctor_id': d.id, 'doctor_name': d.name, 'count': d.appointment_count} for d in appointments_by_doctor]
    }), 200

@bp.route('/doctors', methods=['GET'])
@admin_required
def get_doctors():
    from sqlalchemy import func
    
    doctors = Doctor.query.join(User).all()
    
    # Get today and calculate date ranges
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    month_start = today.replace(day=1)
    
    doctors_list = []
    for d in doctors:
        # Count total unique patients for this doctor
        total_patients = db.session.query(func.count(func.distinct(Appointment.patient_id))).filter(
            Appointment.doctor_id == d.id
        ).scalar() or 0
        
        # Count appointments this week
        appointments_this_week = Appointment.query.filter(
            Appointment.doctor_id == d.id,
            Appointment.appointment_date >= week_start
        ).count()
        
        # Count appointments this month
        appointments_this_month = Appointment.query.filter(
            Appointment.doctor_id == d.id,
            Appointment.appointment_date >= month_start
        ).count()
        
        doctors_list.append({
            'id': d.id,
            'user_id': d.user_id,
            'name': d.name,
            'email': d.user.email,  # Include email for editing
            'specialization': d.specialization,
            'contact': d.contact,
            'location': getattr(d, 'location', ''),
            'experience_years': d.experience_years,
            'consultation_fee': d.consultation_fee,
            'availability_schedule': getattr(d, 'availability_schedule', ''),
            'is_active': d.user.is_active,
            'total_patients': total_patients,
            'appointments_this_week': appointments_this_week,
            'appointments_this_month': appointments_this_month
        })
    
    return jsonify(doctors_list), 200

@bp.route('/doctors/<int:doctor_id>', methods=['GET'])
@admin_required
def get_doctor(doctor_id):
    """Get a specific doctor by ID with statistics"""
    doctor = Doctor.query.get_or_404(doctor_id)
    
    # Calculate doctor statistics
    from sqlalchemy import func
    
    # Total patients treated (unique patients who have appointments with this doctor)
    total_patients = db.session.query(func.count(func.distinct(Appointment.patient_id))).filter(
        Appointment.doctor_id == doctor_id
    ).scalar() or 0
    
    # Appointments this month
    today = date.today()
    first_day_of_month = today.replace(day=1)
    appointments_this_month = Appointment.query.filter(
        Appointment.doctor_id == doctor_id,
        Appointment.appointment_date >= first_day_of_month
    ).count()
    
    # Appointments this week
    week_start = today - timedelta(days=today.weekday())
    appointments_this_week = Appointment.query.filter(
        Appointment.doctor_id == doctor_id,
        Appointment.appointment_date >= week_start
    ).count()
    
    # Calculate average per day (this week)
    days_in_week = 7
    avg_per_day = round(appointments_this_week / days_in_week, 1) if days_in_week > 0 else 0
    
    # Calculate annual income (sum of consultation fees for completed appointments this year)
    year_start = today.replace(month=1, day=1)
    completed_appointments_this_year = Appointment.query.filter(
        Appointment.doctor_id == doctor_id,
        Appointment.appointment_date >= year_start,
        Appointment.status == 'completed'
    ).all()
    
    annual_income = sum(doctor.consultation_fee for _ in completed_appointments_this_year)
    
    return jsonify({
        'id': doctor.id,
        'user_id': doctor.user_id,
        'name': doctor.name,
        'email': doctor.user.email,
        'specialization': doctor.specialization,
        'contact': doctor.contact,
        'location': getattr(doctor, 'location', ''),
        'experience_years': doctor.experience_years,
        'consultation_fee': doctor.consultation_fee,
        'availability_schedule': getattr(doctor, 'availability_schedule', ''),
        'is_active': doctor.user.is_active,
        'statistics': {
            'annual_income': annual_income,
            'total_patients': total_patients,
            'appointments_this_month': appointments_this_month,
            'appointments_this_week': appointments_this_week,
            'average_per_day': avg_per_day
        }
    }), 200

@bp.route('/doctors', methods=['POST'])
@admin_required
def create_doctor():
    try:
        # Check Content-Type
        content_type = request.content_type
        print(f"========== CREATE DOCTOR REQUEST ==========")
        print(f"Request Content-Type: {content_type}")
        print(f"Request method: {request.method}")
        
        # Get JSON data
        try:
            data = request.get_json(force=True)  # force=True to parse even if Content-Type is wrong
        except Exception as json_error:
            print(f"Error parsing JSON: {str(json_error)}")
            raw_data = request.get_data(as_text=True)
            print(f"Raw request data: {raw_data}")
            return jsonify({'error': f'Invalid JSON data: {str(json_error)}'}), 400
        
        # Debug: Log incoming data
        print(f"Received doctor data: {data}")
        print(f"Request method: {request.method}")
        print(f"Request headers: {dict(request.headers)}")
        
        if not data:
            # Try to get raw data
            raw_data = request.get_data(as_text=True)
            print(f"Raw request data: {raw_data}")
            return jsonify({'error': 'No data provided. Please ensure Content-Type is application/json and data is valid JSON.'}), 400

        # Validate required fields
        if not data.get('email') or not data.get('name') or not data.get('specialization'):
            error_msg = f'Email, name, and specialization are required. Received: email={data.get("email")}, name={data.get("name")}, specialization={data.get("specialization")}'
            print(f"Validation error: {error_msg}")
            return jsonify({'error': 'Email, name, and specialization are required'}), 400
        
        # Validate consultation_fee
        consultation_fee = data.get('consultation_fee')
        print(f"Consultation fee received: {consultation_fee} (type: {type(consultation_fee)})")
        
        if consultation_fee is None or consultation_fee == '' or consultation_fee == 0:
            error_msg = f'Consultation fee is required and must be greater than 0. Received: {consultation_fee}'
            print(f"Validation error: {error_msg}")
            return jsonify({'error': 'Consultation fee is required and must be greater than 0'}), 400
        
        try:
            consultation_fee = float(consultation_fee)
            if consultation_fee <= 0:
                error_msg = f'Consultation fee must be a positive number greater than 0. Received: {consultation_fee}'
                print(f"Validation error: {error_msg}")
                return jsonify({'error': 'Consultation fee must be a positive number greater than 0'}), 400
        except (ValueError, TypeError) as e:
            error_msg = f'Consultation fee must be a valid number. Received: {consultation_fee}, Error: {str(e)}'
            print(f"Validation error: {error_msg}")
            return jsonify({'error': 'Consultation fee must be a valid number'}), 400
        
        # Validate availability_schedule
        availability_schedule = data.get('availability_schedule', '').strip()
        print(f"Availability schedule received: '{availability_schedule}'")
        
        if not availability_schedule:
            error_msg = 'Availability schedule is required. Please select a schedule from the dropdown.'
            print(f"Validation error: {error_msg}")
            return jsonify({'error': error_msg}), 400

        existing_user = User.query.filter_by(email=data['email']).first()
        if existing_user:
            return jsonify({'error': 'Email already exists'}), 409

        user = User(email=data['email'], role='doctor', is_active=True)
        password = data.get('password', 'doctor123')
        print(f"Setting password for new doctor user: {data['email']}")
        print(f"Password provided: {'Yes' if data.get('password') else 'No, using default'}")
        user.set_password(password)
        db.session.add(user)
        db.session.flush()  # Flush to get user.id without committing
        print(f"Doctor user created (flushed): ID={user.id}, Email={user.email}")
        
        # Verify password was set correctly
        if user.check_password(password):
            print(f"Password verification successful for new user")
        else:
            print(f"WARNING: Password verification failed for new user!")

        # Check if database has new columns by inspecting the table
        try:
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            doctor_columns = [col['name'] for col in inspector.get_columns('doctors')]
            has_location = 'location' in doctor_columns
            has_availability = 'availability_schedule' in doctor_columns
        except Exception as inspect_error:
            # If inspection fails, assume columns don't exist (safer)
            print(f"Could not inspect table: {str(inspect_error)}")
            has_location = False
            has_availability = False
        
        # Create doctor object based on available columns
        # Ensure all required fields are present and valid
        doctor_data = {
            'user_id': user.id,
            'name': str(data['name']).strip(),
            'specialization': str(data['specialization']).strip(),
            'contact': str(data.get('contact', '')).strip() if data.get('contact') else None,
            'experience_years': int(data.get('experience_years', 0)) if data.get('experience_years') else 0,
            'consultation_fee': float(consultation_fee)
        }
        
        # Validate required fields are not empty after stripping
        if not doctor_data['name']:
            return jsonify({'error': 'Doctor name cannot be empty'}), 400
        if not doctor_data['specialization']:
            return jsonify({'error': 'Specialization cannot be empty'}), 400
        
        # Only add new fields if columns exist
        if has_location:
            doctor_data['location'] = str(data.get('location', '')).strip() if data.get('location') else None
        if has_availability:
            doctor_data['availability_schedule'] = availability_schedule
        
        print(f"Creating doctor with data: {doctor_data}")
        
        try:
            doctor = Doctor(**doctor_data)
            db.session.add(doctor)
            db.session.flush()  # Flush to get the ID without committing
            print(f"Doctor created with ID: {doctor.id}")
        except Exception as create_error:
            db.session.rollback()
            error_msg = str(create_error)
            error_type = type(create_error).__name__
            print(f"Error creating Doctor object: {error_type}: {error_msg}")
            import traceback
            traceback.print_exc()
            
            # Check for validation errors
            if 'not null' in error_msg.lower() or 'nullable' in error_msg.lower():
                return jsonify({
                    'error': f'Missing required field: {error_msg}'
                }), 422
            elif 'no such column' in error_msg.lower() or 'column' in error_msg.lower():
                return jsonify({
                    'error': 'Database schema needs to be updated. Please run: python migrate_doctor_schema.py or python database_setup.py'
                }), 422
            else:
                return jsonify({'error': f'Error creating doctor: {error_msg}'}), 422
        
        try:
            db.session.commit()
            print(f"Doctor committed to database successfully: User ID={user.id}, Doctor ID={doctor.id}")
            
            # Verify doctor profile was created and linked
            verify_doctor = Doctor.query.filter_by(user_id=user.id).first()
            if verify_doctor:
                print(f"Verification: Doctor profile exists with ID={verify_doctor.id}, Name={verify_doctor.name}")
            else:
                print(f"WARNING: Doctor profile not found after creation for user {user.id}")
        except Exception as db_error:
            db.session.rollback()
            error_msg = str(db_error)
            error_type = type(db_error).__name__
            print(f"Database commit error: {error_type}: {error_msg}")
            import traceback
            traceback.print_exc()
            
            # Check if it's a column missing error
            if 'no such column' in error_msg.lower() or 'column' in error_msg.lower():
                return jsonify({
                    'error': 'Database schema needs to be updated. Please run: python migrate_doctor_schema.py or python database_setup.py'
                }), 422
            elif 'not null' in error_msg.lower() or 'nullable' in error_msg.lower():
                return jsonify({
                    'error': f'Missing required field: {error_msg}'
                }), 422
            else:
                return jsonify({'error': f'Database error: {error_msg}'}), 500

        # Create availability records based on schedule
        if availability_schedule:
            try:
                create_availability_from_schedule(doctor.id, availability_schedule)
            except Exception as e:
                print(f"Warning: Could not create availability: {str(e)}")

        # Invalidate cache for doctor search and availability endpoints
        try:
            cache.clear()
        except Exception as cache_error:
            # Don't fail doctor creation if cache backend (e.g. Redis) is unavailable
            print(f"Warning: could not clear cache after creating doctor: {cache_error}")

        return jsonify({
            'message': 'Doctor created successfully',
            'id': doctor.id,
            'doctor': {
                'id': doctor.id,
                'name': doctor.name,
                'specialization': doctor.specialization,
                'location': getattr(doctor, 'location', ''),
                'consultation_fee': doctor.consultation_fee,
                'availability_schedule': getattr(doctor, 'availability_schedule', '')
            }
        }), 201
    except Exception as e:
        db.session.rollback()
        error_msg = str(e)
        error_type = type(e).__name__
        print(f"Error creating doctor: {error_type}: {error_msg}")
        print(f"Full traceback:")
        import traceback
        traceback.print_exc()
        
        # Check if it's a validation error that should return 422
        if 'validation' in error_msg.lower() or 'invalid' in error_msg.lower():
            return jsonify({'error': f'Validation error: {error_msg}'}), 422
        else:
            return jsonify({'error': f'Failed to create doctor: {error_msg}'}), 500

def create_availability_from_schedule(doctor_id, schedule_str):
    """Parse availability schedule string and create availability records"""
    # Parse schedule like "Mon-Fri 11AM-6PM" or "Mon-Tue 12PM-5PM"
    try:
        # Extract days and times from schedule
        # This is a simplified parser - you can enhance it
        parts = schedule_str.split()
        if len(parts) >= 2:
            days_part = parts[0]  # e.g., "Mon-Fri"
            time_part = ' '.join(parts[1:])  # e.g., "11AM-6PM"
            
            # Parse days range
            if '-' in days_part:
                start_day, end_day = days_part.split('-')
                days = get_days_between(start_day, end_day)
            else:
                days = [days_part]
            
            # Parse time range
            if '-' in time_part:
                time_from_str, time_to_str = time_part.split('-')
                time_from = parse_time(time_from_str.strip())
                time_to = parse_time(time_to_str.strip())
                
                # Create availability for next 30 days
                today = date.today()
                for i in range(30):
                    curr_date = today + timedelta(days=i)
                    day_name = curr_date.strftime('%A')[:3]  # Mon, Tue, etc.
                    
                    if day_name in days:
                        availability = DoctorAvailability(
                            doctor_id=doctor_id,
                            day_of_week=day_name,
                            date=curr_date,
                            time_from=time_from,
                            time_to=time_to,
                            is_available=True
                        )
                        db.session.add(availability)
                
                db.session.commit()
    except Exception as e:
        print(f"Error creating availability: {str(e)}")

def get_days_between(start_day, end_day):
    """Get list of days between start and end day"""
    days_map = {
        'Mon': 0, 'Tue': 1, 'Wed': 2, 'Thu': 3, 'Thur': 3, 'Fri': 4, 'Sat': 5, 'Sun': 6,
        'Monday': 0, 'Tuesday': 1, 'Wednesday': 2, 'Thursday': 3,
        'Friday': 4, 'Saturday': 5, 'Sunday': 6
    }
    
    # Normalize day names (handle "Thur" vs "Thu")
    start_day_norm = start_day[:3].capitalize()
    if start_day_norm == 'Thur':
        start_day_norm = 'Thu'
    end_day_norm = end_day[:3].capitalize()
    if end_day_norm == 'Thur':
        end_day_norm = 'Thu'
    
    start = days_map.get(start_day_norm, 0)
    end = days_map.get(end_day_norm, 4)
    
    day_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    if start <= end:
        return day_names[start:end+1]
    else:
        return day_names[start:] + day_names[:end+1]

def parse_time(time_str):
    """Parse time string like '11AM' or '6PM' to time object"""
    time_str = time_str.upper().replace(' ', '')
    if 'AM' in time_str or 'PM' in time_str:
        time_part = time_str.replace('AM', '').replace('PM', '')
        if ':' in time_part:
            hour, minute = map(int, time_part.split(':'))
        else:
            hour = int(time_part)
            minute = 0
        
        if 'PM' in time_str and hour != 12:
            hour += 12
        elif 'AM' in time_str and hour == 12:
            hour = 0
        
        return time(hour, minute)
    return time(9, 0)  # Default

@bp.route('/doctors/<int:doctor_id>', methods=['PUT'])
@admin_required
def update_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    data = request.get_json()

    doctor.name = data.get('name', doctor.name)
    doctor.specialization = data.get('specialization', doctor.specialization)
    doctor.contact = data.get('contact', doctor.contact)
    doctor.location = data.get('location', doctor.location)
    doctor.experience_years = data.get('experience_years', doctor.experience_years)
    doctor.consultation_fee = float(data.get('consultation_fee', doctor.consultation_fee))
    doctor.availability_schedule = data.get('availability_schedule', doctor.availability_schedule)

    # Update availability if schedule changed
    if 'availability_schedule' in data and data['availability_schedule']:
        # Delete old availability
        DoctorAvailability.query.filter_by(doctor_id=doctor_id).delete()
        # Create new availability
        create_availability_from_schedule(doctor_id, data['availability_schedule'])

    db.session.commit()
    
    # Invalidate cache for doctor search and availability endpoints
    cache.clear()
    
    return jsonify({'message': 'Doctor updated successfully'}), 200

@bp.route('/search', methods=['GET'])
@admin_required
def search_all():
    """Unified search endpoint for admin to search doctors, patients, and appointments"""
    query = request.args.get('q', '').strip()
    
    if not query or len(query) < 2:
        return jsonify({
            'doctors': [],
            'patients': [],
            'appointments': []
        }), 200
    
    results = {
        'doctors': [],
        'patients': [],
        'appointments': []
    }
    
    # Search doctors
    doctors = Doctor.query.join(User).filter(
        db.or_(
            Doctor.name.ilike(f'%{query}%'),
            Doctor.specialization.ilike(f'%{query}%'),
            Doctor.contact.ilike(f'%{query}%'),
            User.email.ilike(f'%{query}%')
        ),
        User.is_active == True
    ).limit(10).all()
    
    results['doctors'] = [{
        'id': d.id,
        'name': d.name,
        'email': d.user.email,
        'specialization': d.specialization,
        'contact': d.contact,
        'location': getattr(d, 'location', ''),
        'consultation_fee': d.consultation_fee,
        'availability_schedule': getattr(d, 'availability_schedule', '')
    } for d in doctors]
    
    # Search patients
    patients = Patient.query.join(User).filter(
        db.or_(
            Patient.name.ilike(f'%{query}%'),
            Patient.contact.ilike(f'%{query}%'),
            User.email.ilike(f'%{query}%')
        ),
        User.is_active == True
    ).limit(10).all()
    
    results['patients'] = [{
        'id': p.id,
        'name': p.name,
        'email': p.user.email,
        'age': p.age,
        'gender': p.gender,
        'contact': p.contact,
        'address': p.address
    } for p in patients]
    
    # Search appointments
    appointments = Appointment.query.join(Patient).join(Doctor).filter(
        db.or_(
            Patient.name.ilike(f'%{query}%'),
            Doctor.name.ilike(f'%{query}%'),
            Appointment.reason.ilike(f'%{query}%')
        )
    ).order_by(Appointment.appointment_date.desc()).limit(10).all()
    
    results['appointments'] = [{
        'id': a.id,
        'patient_name': a.patient.name,
        'doctor_name': a.doctor.name,
        'appointment_date': a.appointment_date.isoformat() if a.appointment_date else None,
        'appointment_time': a.appointment_time.isoformat() if a.appointment_time else None,
        'status': a.status,
        'reason': a.reason
    } for a in appointments]
    
    return jsonify(results), 200

@bp.route('/doctors/<int:doctor_id>/blacklist', methods=['PUT'])
@admin_required
def blacklist_doctor(doctor_id):
    """Blacklist or unblacklist a doctor"""
    doctor = Doctor.query.get_or_404(doctor_id)
    data = request.get_json()
    is_active = data.get('is_active', False)
    
    user = doctor.user
    user.is_active = is_active
    db.session.commit()
    
    status = 'unblacklisted' if is_active else 'blacklisted'
    return jsonify({
        'message': f'Doctor {status} successfully',
        'is_active': is_active
    }), 200

@bp.route('/doctors/<int:doctor_id>', methods=['DELETE'])
@admin_required
def delete_doctor(doctor_id):
    """Delete/Blacklist a doctor (legacy endpoint, use /blacklist instead)"""
    doctor = Doctor.query.get_or_404(doctor_id)
    user = doctor.user
    user.is_active = False
    db.session.commit()
    
    # Invalidate cache for doctor search and availability endpoints
    cache.clear()
    
    return jsonify({'message': 'Doctor blacklisted successfully', 'is_active': False}), 200

@bp.route('/patients', methods=['GET', 'POST'])
@admin_required
def patients_list():
    if request.method == 'GET':
        
        # Include all patients (both active and blacklisted) so admin can manage them
        patients = Patient.query.join(User).all()
        patients_list = []
        
        for p in patients:
            # Get first appointment to get original disease category and admission date
            first_appointment = Appointment.query.filter_by(patient_id=p.id).order_by(
                Appointment.appointment_date.asc()
            ).first()
            
            # Get disease from first appointment (original booking disease category)
            disease = 'Not specified'
            if first_appointment and first_appointment.reason:
                disease = first_appointment.reason
            
            # Get most recent appointment for symptoms and treatment info
            latest_appointment = Appointment.query.filter_by(patient_id=p.id).order_by(
                Appointment.appointment_date.desc(), Appointment.appointment_time.desc()
            ).first()
            
            symptoms = ''
            treatment_info = ''
            
            if latest_appointment:
                # Get symptoms from latest appointment or treatment notes
                if latest_appointment.treatment and latest_appointment.treatment.notes:
                    symptoms = latest_appointment.treatment.notes
                elif latest_appointment.reason and latest_appointment != first_appointment:
                    # Only use latest appointment reason as symptoms if it's different from first
                    symptoms = latest_appointment.reason
                
                # Get treatment/prescription info
                if latest_appointment.treatment and latest_appointment.treatment.prescription:
                    treatment_info = latest_appointment.treatment.prescription
            
            # Calculate days admitted (from first appointment date)
            days_admitted = 0
            if first_appointment:
                days_admitted = (date.today() - first_appointment.appointment_date).days
                if days_admitted < 0:
                    days_admitted = 0
            
            # For now, total_cost will be 0 (can be updated via edit)
            # In future, this could be calculated from treatments or stored in Patient model
            total_cost = getattr(p, 'total_cost', 0) or 0
            
            patients_list.append({
                'id': p.id,
                'user_id': p.user_id,
                'name': p.name,
                'age': p.age,
                'gender': p.gender,
                'contact': p.contact,
                'address': p.address,
                'blood_group': p.blood_group,
                'allergies': p.allergies,
                'email': p.user.email,
                'is_active': p.user.is_active,
                'total_visits': p.appointments.count(),
                'disease': disease,
                'symptoms': symptoms,
                'treatment': treatment_info,
                'days_admitted': days_admitted,
                'total_cost': total_cost
            })
        
        return jsonify(patients_list), 200
    
    elif request.method == 'POST':
        # Create new patient
        data = request.get_json()
        
        # Validate required fields
        if not data.get('email') or not data.get('name'):
            return jsonify({'error': 'Email and name are required'}), 400
        
        # Check if email already exists
        existing_user = User.query.filter_by(email=data['email']).first()
        if existing_user:
            return jsonify({'error': 'Email already exists'}), 409
        
        # Create user account
        user = User(
            email=data['email'],
            role='patient',
            is_active=True
        )
        user.set_password(data.get('password', 'patient123'))
        db.session.add(user)
        db.session.flush()  # Flush to get user.id without committing
        
        # Create patient profile
        patient = Patient(
            user_id=user.id,
            name=data['name'].strip(),
            age=data.get('age'),
            gender=data.get('gender'),
            contact=data.get('contact', '').strip() if data.get('contact') else None,
            address=data.get('address', '').strip() if data.get('address') else None,
            blood_group=data.get('blood_group') if data.get('blood_group') else None,
            allergies=data.get('allergies', '').strip() if data.get('allergies') else None
        )
        db.session.add(patient)
        db.session.commit()
        
        print(f"Patient created successfully: User ID={user.id}, Patient ID={patient.id}, Email={user.email}")
        
        # Verify patient profile was created
        verify_patient = Patient.query.filter_by(user_id=user.id).first()
        if verify_patient:
            print(f"Verification: Patient profile exists with ID={verify_patient.id}")
        else:
            print(f"WARNING: Patient profile not found after creation for user {user.id}")
        
        return jsonify({
            'message': 'Patient created successfully',
            'id': patient.id,
            'patient': {
                'id': patient.id,
                'name': patient.name,
                'email': user.email,
                'age': patient.age,
                'gender': patient.gender,
                'contact': patient.contact,
                'address': patient.address,
                'blood_group': patient.blood_group,
                'allergies': patient.allergies
            }
        }), 201

@bp.route('/patients/<int:patient_id>/blacklist', methods=['PUT'])
@admin_required
def blacklist_patient(patient_id):
    """Blacklist or unblacklist a patient"""
    patient = Patient.query.get_or_404(patient_id)
    data = request.get_json()
    is_active = data.get('is_active', False)
    
    user = patient.user
    user.is_active = is_active
    db.session.commit()
    
    status = 'unblacklisted' if is_active else 'blacklisted'
    return jsonify({
        'message': f'Patient {status} successfully',
        'is_active': is_active
    }), 200

@bp.route('/patients/<int:patient_id>', methods=['GET', 'PUT', 'DELETE'])
@admin_required
def patient_detail(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    
    if request.method == 'GET':
        # Get most recent appointment
        latest_appointment = Appointment.query.filter_by(patient_id=patient.id).order_by(
            Appointment.appointment_date.desc(), Appointment.appointment_time.desc()
        ).first()
        
        # Get disease from first appointment (original booking disease category)
        # This is the disease category selected when booking the appointment
        disease = 'Not specified'
        symptoms = ''
        treatment_info = ''
        admission_date = None
        
        # Get first appointment to get original disease category and admission date
        first_appointment = Appointment.query.filter_by(patient_id=patient.id).order_by(
            Appointment.appointment_date.asc()
        ).first()
        
        if first_appointment:
            # Use the reason from first appointment as disease (this is the disease_category from booking)
            if first_appointment.reason:
                disease = first_appointment.reason
            admission_date = first_appointment.appointment_date.isoformat() if first_appointment.appointment_date else None
        
        # Get latest appointment for symptoms and treatment info
        if latest_appointment:
            # Get symptoms from latest appointment or treatment notes
            if latest_appointment.treatment and latest_appointment.treatment.notes:
                symptoms = latest_appointment.treatment.notes
            elif latest_appointment.reason and latest_appointment != first_appointment:
                # Only use latest appointment reason as symptoms if it's different from first
                symptoms = latest_appointment.reason
            
            # Get treatment/prescription info
            if latest_appointment.treatment:
                if latest_appointment.treatment.prescription:
                    treatment_info = latest_appointment.treatment.prescription
        
        # Calculate days admitted (already calculated above with first_appointment)
        days_admitted = 0
        if first_appointment:
            days_admitted = (date.today() - first_appointment.appointment_date).days
            if days_admitted < 0:
                days_admitted = 0
        
        # For now, total_cost will be 0 (can be updated via edit)
        total_cost = getattr(patient, 'total_cost', 0) or 0
        
        return jsonify({
            'id': patient.id,
            'user_id': patient.user_id,
            'name': patient.name,
            'age': patient.age,
            'gender': patient.gender,
            'contact': patient.contact,
            'address': patient.address,
            'blood_group': patient.blood_group,
            'allergies': patient.allergies,
            'email': patient.user.email,
            'is_active': patient.user.is_active,
            'total_visits': patient.appointments.count(),
            'disease': disease,
            'symptoms': symptoms,
            'treatment': treatment_info,
            'days_admitted': days_admitted,
            'admission_date': admission_date,
            'total_cost': total_cost
        }), 200
    
    elif request.method == 'PUT':
        data = request.get_json()
        
        # Prevent editing name, age, gender - these fields are read-only
        # Only allow editing: contact, address, blood_group, allergies, disease, treatment, days_admitted, total_cost, symptoms
        if 'contact' in data:
            patient.contact = data['contact'].strip() if data['contact'] else None
        if 'address' in data:
            patient.address = data['address'].strip() if data['address'] else None
        if 'blood_group' in data:
            patient.blood_group = data['blood_group'] if data['blood_group'] else None
        if 'allergies' in data:
            patient.allergies = data['allergies'].strip() if data['allergies'] else None
        
        # Update disease, treatment, symptoms
        # Get most recent appointment to update
        latest_appointment = Appointment.query.filter_by(patient_id=patient.id).order_by(
            Appointment.appointment_date.desc(), Appointment.appointment_time.desc()
        ).first()
        
        if latest_appointment:
            # Update appointment reason (disease/symptoms)
            if 'disease' in data:
                latest_appointment.reason = data['disease'].strip() if data.get('disease') else latest_appointment.reason
            if 'symptoms' in data:
                latest_appointment.reason = data['symptoms'].strip() if data.get('symptoms') else latest_appointment.reason
            
            # Update or create treatment record
            if 'treatment' in data or 'symptoms' in data or 'disease' in data:
                treatment = latest_appointment.treatment
                if not treatment:
                    # Create new treatment if it doesn't exist
                    treatment = Treatment(
                        appointment_id=latest_appointment.id,
                        diagnosis=data.get('disease', '') or latest_appointment.reason or 'Not specified',
                        prescription=data.get('treatment', ''),
                        notes=data.get('symptoms', '')
                    )
                    db.session.add(treatment)
                else:
                    # Update existing treatment
                    if 'disease' in data:
                        treatment.diagnosis = data['disease'].strip() if data.get('disease') else treatment.diagnosis
                    if 'treatment' in data:
                        treatment.prescription = data['treatment'].strip() if data.get('treatment') else treatment.prescription
                    if 'symptoms' in data:
                        treatment.notes = data['symptoms'].strip() if data.get('symptoms') else treatment.notes
        
        db.session.commit()
        
        # Return updated patient data with disease, treatment, symptoms
        latest_appointment_updated = Appointment.query.filter_by(patient_id=patient.id).order_by(
            Appointment.appointment_date.desc(), Appointment.appointment_time.desc()
        ).first()
        
        disease = 'Not specified'
        symptoms = ''
        treatment_info = ''
        
        if latest_appointment_updated:
            if latest_appointment_updated.reason:
                disease = latest_appointment_updated.reason
                symptoms = latest_appointment_updated.reason
            if latest_appointment_updated.treatment:
                if latest_appointment_updated.treatment.diagnosis:
                    disease = latest_appointment_updated.treatment.diagnosis
                if latest_appointment_updated.treatment.notes:
                    symptoms = latest_appointment_updated.treatment.notes
                if latest_appointment_updated.treatment.prescription:
                    treatment_info = latest_appointment_updated.treatment.prescription
        
        first_appointment = Appointment.query.filter_by(patient_id=patient.id).order_by(
            Appointment.appointment_date.asc()
        ).first()
        
        days_admitted = 0
        if first_appointment:
            days_admitted = (date.today() - first_appointment.appointment_date).days
            if days_admitted < 0:
                days_admitted = 0
        
        return jsonify({
            'message': 'Patient updated successfully',
            'patient': {
                'id': patient.id,
                'name': patient.name,
                'age': patient.age,
                'gender': patient.gender,
                'contact': patient.contact,
                'address': patient.address,
                'blood_group': patient.blood_group,
                'allergies': patient.allergies,
                'disease': disease,
                'symptoms': symptoms,
                'treatment': treatment_info,
                'days_admitted': days_admitted,
                'total_cost': data.get('total_cost', 0)
            }
        }), 200
    
    elif request.method == 'DELETE':
        # Blacklist/Deactivate patient
        user = patient.user
        user.is_active = False
        db.session.commit()
        return jsonify({'message': 'Patient blacklisted successfully', 'is_active': False}), 200

@bp.route('/appointments', methods=['GET'])
@admin_required
def get_all_appointments():
    appointments = Appointment.query.order_by(Appointment.appointment_date.desc()).all()
    return jsonify([{
        'id': a.id,
        'patient_name': a.patient.name,
        'doctor_name': a.doctor.name,
        'doctor_specialization': a.doctor.specialization,
        'appointment_date': a.appointment_date.isoformat(),
        'appointment_time': a.appointment_time.strftime('%H:%M') if a.appointment_time else None,
        'status': a.status,
        'reason': a.reason or 'Not specified',
        'appointment_type': getattr(a, 'appointment_type', None) or 'Consultation',
        'department': a.doctor.specialization,
        'disease_category': a.reason or 'General Consultation',  # Use reason as disease_category
        'diagnosis': a.treatment.diagnosis if a.treatment and a.treatment.diagnosis else None
    } for a in appointments]), 200
