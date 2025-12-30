from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db, cache
from app.models import Patient, Appointment, Doctor, Department, Treatment, User, Medicine, DoctorAvailability
from datetime import date, datetime, timedelta

bp = Blueprint('patient', __name__, url_prefix='/api/patient')

def patient_required(fn):
    @jwt_required()
    def wrapper(*args, **kwargs):
        try:
            from flask_jwt_extended import get_jwt
            user_id = get_jwt_identity()
            claims = get_jwt()
            user_role = claims.get('role')
            
            if not user_role:
                user = User.query.get(int(user_id)) if user_id and user_id.isdigit() else None
                if not user:
                    return jsonify({'error': 'User not found'}), 401
                user_role = user.role
            
            if user_role != 'patient':
                return jsonify({'error': 'Patient access required'}), 403
            return fn(*args, **kwargs)
        except Exception as e:
            return jsonify({'error': f'Authentication error: {str(e)}'}), 401
    wrapper.__name__ = fn.__name__
    return wrapper

@bp.route('/dashboard', methods=['GET'])
@patient_required
def get_dashboard():
    # get_jwt_identity() returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    patient = Patient.query.filter_by(user_id=user_id_int).first()
    
    if not patient:
        return jsonify({'error': 'Patient profile not found'}), 404

    # Get all appointment stats for this patient
    total_appointments = Appointment.query.filter(
        Appointment.patient_id == patient.id
    ).count()
    
    upcoming_appointments = Appointment.query.filter(
        Appointment.patient_id == patient.id,
        Appointment.status == 'booked',
        Appointment.appointment_date >= date.today()
    ).count()
    
    completed_appointments = Appointment.query.filter(
        Appointment.patient_id == patient.id,
        Appointment.status == 'completed'
    ).count()
    
    # Get medicines count from inventory
    medicines_count = Medicine.query.count()

    departments = Department.query.all()
    doctors_available = Doctor.query.filter_by().count()

    return jsonify({
        'patient_name': patient.name,
        'total_appointments': total_appointments,
        'upcoming_appointments': upcoming_appointments,
        'completed_appointments': completed_appointments,
        'medicines_count': medicines_count,
        'total_departments': len(departments),
        'doctors_available': doctors_available
    }), 200

@bp.route('/appointments', methods=['GET'])
@patient_required
def get_appointments():
    # get_jwt_identity() returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    patient = Patient.query.filter_by(user_id=user_id_int).first()
    
    if not patient:
        return jsonify({'error': 'Patient profile not found'}), 404

    appointments = Appointment.query.filter_by(patient_id=patient.id).order_by(
        Appointment.appointment_date.desc()
    ).all()

    return jsonify([{
        'id': a.id,
        'patient_name': a.patient.name,
        'doctor_name': a.doctor.name,
        'doctor_specialization': a.doctor.specialization,
        'appointment_date': a.appointment_date.isoformat(),
        'appointment_time': a.appointment_time.isoformat(),
        'status': a.status,
        'reason': a.reason,
        'disease_category': a.reason  # Map reason to disease_category for frontend compatibility
    } for a in appointments]), 200

@bp.route('/treatment-history', methods=['GET'])
@patient_required
def get_treatment_history():
    # get_jwt_identity() returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    patient = Patient.query.filter_by(user_id=user_id_int).first()
    
    if not patient:
        return jsonify({'error': 'Patient profile not found'}), 404

    completed_appointments = Appointment.query.filter_by(
        patient_id=patient.id,
        status='completed'
    ).order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc()).all()

    return jsonify([{
        'id': a.id,
        'appointment_id': a.id,
        'doctor_name': a.doctor.name,
        'doctor_specialization': a.doctor.specialization if a.doctor else None,
        'date': a.appointment_date.isoformat() if a.appointment_date else None,
        'time': a.appointment_time.strftime('%H:%M:%S') if a.appointment_time else None,
        'appointment_date': a.appointment_date.isoformat() if a.appointment_date else None,
        'appointment_time': a.appointment_time.strftime('%H:%M:%S') if a.appointment_time else None,
        'diagnosis': a.treatment.diagnosis if a.treatment and a.treatment.diagnosis else None,
        'prescription': a.treatment.prescription if a.treatment and a.treatment.prescription else None,
        'notes': a.treatment.notes if a.treatment and a.treatment.notes else None,
        'next_visit_date': a.treatment.next_visit_date.isoformat() if a.treatment and a.treatment.next_visit_date else None
    } for a in completed_appointments]), 200

@bp.route('/profile', methods=['GET', 'PUT'])
@patient_required
def profile():
    # get_jwt_identity() returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    patient = Patient.query.filter_by(user_id=user_id_int).first()
    
    if not patient:
        return jsonify({'error': 'Patient profile not found'}), 404

    if request.method == 'GET':
        return jsonify({
            'id': patient.id,
            'name': patient.name,
            'age': patient.age,
            'gender': patient.gender,
            'contact': patient.contact,
            'address': patient.address,
            'blood_group': patient.blood_group,
            'allergies': patient.allergies,
            'email': patient.user.email
        }), 200

    elif request.method == 'PUT':
        data = request.get_json()
        patient.name = data.get('name', patient.name)
        patient.age = data.get('age', patient.age)
        patient.gender = data.get('gender', patient.gender)
        patient.contact = data.get('contact', patient.contact)
        patient.address = data.get('address', patient.address)
        patient.blood_group = data.get('blood_group', patient.blood_group)
        patient.allergies = data.get('allergies', patient.allergies)

        db.session.commit()
        
        # Invalidate cache for patient search endpoint
        cache.clear()
        
        return jsonify({'message': 'Profile updated successfully'}), 200

@bp.route('/export-treatment-csv', methods=['POST'])
@patient_required
def export_treatment_csv():
    """Trigger CSV export of patient treatment history"""
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    patient = Patient.query.filter_by(user_id=user_id_int).first()
    
    if not patient:
        return jsonify({'error': 'Patient profile not found'}), 404
    
    # Get patient information
    patient_email = patient.user.email
    patient_name = patient.name
    
    # Trigger Celery task
    import run
    task = run.export_patient_treatment_csv.delay(
        patient_id=patient.id,
        patient_email=patient_email,
        patient_name=patient_name
    )
    
    return jsonify({
        'message': 'CSV export initiated. You will be notified via email when ready.',
        'task_id': task.id
    }), 202

@bp.route('/doctors/<int:doctor_id>', methods=['GET'])
@patient_required
def get_doctor_details(doctor_id):
    doctor = Doctor.query.get(doctor_id)
    
    if not doctor:
        return jsonify({'error': 'Doctor not found'}), 404
    
    # Get doctor availability
    availability_list = []
    availabilities = DoctorAvailability.query.filter_by(doctor_id=doctor_id).all()
    for avail in availabilities:
        availability_list.append({
            'day': avail.day_of_week,
            'date': avail.date.isoformat() if avail.date else None,
            'time_from': avail.time_from.strftime('%H:%M') if avail.time_from else None,
            'time_to': avail.time_to.strftime('%H:%M') if avail.time_to else None,
            'is_available': avail.is_available
        })
    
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
        Appointment.status == 'completed',
        Appointment.appointment_date >= year_start
    ).count()
    annual_income = completed_appointments_this_year * (doctor.consultation_fee or 0)
    
    return jsonify({
        'id': doctor.id,
        'name': doctor.name,
        'specialization': doctor.specialization,
        'contact': doctor.contact,
        'location': doctor.location,
        'experience_years': doctor.experience_years,
        'consultation_fee': doctor.consultation_fee,
        'availability_schedule': doctor.availability_schedule,
        'email': doctor.user.email,
        'is_active': doctor.user.is_active,
        'availability': availability_list,
        'statistics': {
            'total_patients': total_patients,
            'appointments_this_month': appointments_this_month,
            'appointments_this_week': appointments_this_week,
            'average_per_day': avg_per_day,
            'annual_income': annual_income
        }
    }), 200

@bp.route('/doctors', methods=['GET'])
@patient_required
def get_doctors():
    """Get all active doctors for patient view"""
    doctors = Doctor.query.join(User).filter(User.is_active == True).all()
    return jsonify([{
        'id': d.id,
        'name': d.name,
        'specialization': d.specialization,
        'contact': d.contact,
        'location': getattr(d, 'location', ''),
        'experience_years': d.experience_years or 0,
        'consultation_fee': d.consultation_fee,
        'availability_schedule': getattr(d, 'availability_schedule', ''),
        'is_active': d.user.is_active
    } for d in doctors]), 200
