from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db, cache
from app.models import Doctor, Appointment, Treatment, Patient, DoctorAvailability
from datetime import datetime, date, time, timedelta
from sqlalchemy import or_, and_, func

bp = Blueprint('doctor', __name__, url_prefix='/api/doctor')

def doctor_required(fn):
    @jwt_required()
    def wrapper(*args, **kwargs):
        try:
            from flask_jwt_extended import get_jwt
            user_id = get_jwt_identity()
            claims = get_jwt()
            user_role = claims.get('role')
            
            if not user_role:
                from app.models import User
                user = User.query.get(int(user_id)) if user_id and user_id.isdigit() else None
                if not user:
                    return jsonify({'error': 'User not found'}), 401
                user_role = user.role
            
            if user_role != 'doctor':
                return jsonify({'error': 'Doctor access required'}), 403
            return fn(*args, **kwargs)
        except Exception as e:
            return jsonify({'error': f'Authentication error: {str(e)}'}), 401
    wrapper.__name__ = fn.__name__
    return wrapper

@bp.route('/dashboard', methods=['GET'])
@doctor_required
def get_dashboard():
    # get_jwt_identity() now returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    
    today = date.today()
    yesterday = today - timedelta(days=1)
    
    # Calculate date ranges
    first_day_of_month = today.replace(day=1)
    last_day_of_last_month = first_day_of_month - timedelta(days=1)
    first_day_of_last_month = last_day_of_last_month.replace(day=1)
    
    # Total consultations (all completed appointments)
    total_consultations = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.status == 'completed'
    ).count()
    
    # Total consultations last month
    total_consultations_last_month = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.status == 'completed',
        Appointment.appointment_date >= first_day_of_last_month,
        Appointment.appointment_date <= last_day_of_last_month
    ).count()
    
    # Calculate percentage change
    consultation_change = 0
    if total_consultations_last_month > 0:
        consultation_change = round(((total_consultations - total_consultations_last_month) / total_consultations_last_month) * 100, 1)
    elif total_consultations > 0:
        consultation_change = 100.0
    
    # Upcoming patients (unique patients with booked appointments)
    upcoming_patients = db.session.query(func.count(func.distinct(Appointment.patient_id))).filter(
        Appointment.doctor_id == doctor.id,
        Appointment.appointment_date >= today,
        Appointment.status.in_(['booked', 'scheduled'])
    ).scalar() or 0
    
    # Completed today
    completed_today = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.appointment_date == today,
        Appointment.status == 'completed'
    ).count()
    
    # Completed yesterday
    completed_yesterday = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.appointment_date == yesterday,
        Appointment.status == 'completed'
    ).count()
    
    completed_change = completed_today - completed_yesterday
    
    # Total patients (unique patients)
    total_patients = db.session.query(func.count(func.distinct(Appointment.patient_id))).filter(
        Appointment.doctor_id == doctor.id
    ).scalar() or 0
    
    # Return patients (patients with more than 1 appointment)
    return_patients = db.session.query(
        Appointment.patient_id
    ).filter(
        Appointment.doctor_id == doctor.id
    ).group_by(Appointment.patient_id).having(func.count(Appointment.id) > 1).count()
    
    # Today's appointments - only future time slots
    now = datetime.now()
    current_time = now.time()
    today_appointments = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.appointment_date == today,
        Appointment.appointment_time >= current_time
    ).all()
    
    # Upcoming appointments (next 7 days)
    week_end = today + timedelta(days=7)
    upcoming_appointments = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.appointment_date >= today,
        Appointment.appointment_date <= week_end,
        Appointment.status.in_(['booked', 'scheduled'])
    ).order_by(Appointment.appointment_date, Appointment.appointment_time).all()
    
    # Get appointment requests - only future appointments (from now onwards)
    now = datetime.now()
    current_time = now.time()
    
    # Filter: date > today OR (date == today AND time >= current time)
    appointment_requests = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.status.in_(['booked', 'pending', 'scheduled']),
        or_(
            Appointment.appointment_date > today,
            and_(
                Appointment.appointment_date == today,
                Appointment.appointment_time >= current_time
            )
        )
    ).order_by(Appointment.appointment_date.asc(), Appointment.appointment_time.asc()).all()
    
    # Get patient appointment counts
    patient_appointment_counts = db.session.query(
        Patient.id,
        Patient.name,
        Patient.gender,
        func.count(Appointment.id).label('appointment_count')
    ).join(Appointment).filter(
        Appointment.doctor_id == doctor.id
    ).group_by(Patient.id, Patient.name, Patient.gender).order_by(
        func.count(Appointment.id).desc()
    ).limit(10).all()
    
    # Activity graph data (last 7 months)
    activity_data = []
    for i in range(6, -1, -1):  # Last 7 months including current
        month_date = today.replace(day=1) - timedelta(days=30 * i)
        month_start = month_date.replace(day=1)
        if month_date.month == 12:
            month_end = month_date.replace(year=month_date.year + 1, month=1, day=1) - timedelta(days=1)
        else:
            month_end = month_date.replace(month=month_date.month + 1, day=1) - timedelta(days=1)
        
        consultations_count = Appointment.query.filter(
            Appointment.doctor_id == doctor.id,
            Appointment.status == 'completed',
            Appointment.appointment_date >= month_start,
            Appointment.appointment_date <= month_end
        ).count()
        
        patients_count = db.session.query(func.count(func.distinct(Appointment.patient_id))).filter(
            Appointment.doctor_id == doctor.id,
            Appointment.appointment_date >= month_start,
            Appointment.appointment_date <= month_end
        ).scalar() or 0
        
        activity_data.append({
            'month': month_date.strftime('%b'),
            'consultations': consultations_count,
            'patients': patients_count
        })
    
    # Recent patients with their details
    recent_patients_list = []
    for patient_data in patient_appointment_counts[:5]:  # Top 5 patients
        # Get latest appointment for disease/status
        latest_appointment = Appointment.query.filter_by(
            doctor_id=doctor.id,
            patient_id=patient_data.id
        ).order_by(Appointment.appointment_date.desc()).first()
        
        recent_patients_list.append({
            'id': patient_data.id,
            'name': patient_data.name,
            'gender': patient_data.gender or 'Not specified',
            'disease': latest_appointment.reason if latest_appointment and latest_appointment.reason else 'General Consultation',
            'status': 'Outpatient',
            'appointment_count': patient_data.appointment_count
        })
    
    return jsonify({
        'doctor_name': doctor.name,
        'doctor_specialization': doctor.specialization,
        'total_consultations': total_consultations,
        'consultation_change_percent': consultation_change,
        'upcoming_patients': upcoming_patients,
        'completed_today': completed_today,
        'completed_change': completed_change,
        'total_patients': total_patients,
        'return_patients': return_patients,
        'today_appointments': len(today_appointments),
        'upcoming_appointments': [{
            'id': a.id,
            'patient_id': a.patient_id,
            'patient_name': a.patient.name,
            'appointment_date': a.appointment_date.isoformat(),
            'appointment_time': a.appointment_time.isoformat(),
            'status': a.status,
            'reason': a.reason or 'Consultation'
        } for a in upcoming_appointments],
        'appointment_requests': [{
            'id': a.id,
            'patient_id': a.patient_id,
            'patient_name': a.patient.name,
            'appointment_date': a.appointment_date.isoformat(),
            'appointment_time': a.appointment_time.isoformat(),
            'status': a.status,
            'reason': a.reason or 'Consultation'
        } for a in appointment_requests],
        'patient_appointment_counts': [{
            'patient_id': p.id,
            'patient_name': p.name,
            'appointment_count': p.appointment_count
        } for p in patient_appointment_counts],
        'activity_data': activity_data,
        'recent_patients': recent_patients_list,
        'appointments': [{
            'id': a.id,
            'patient_name': a.patient.name,
            'time': a.appointment_time.isoformat(),
            'status': a.status,
            'reason': a.reason
        } for a in today_appointments]
    }), 200

@bp.route('/appointments', methods=['GET'])
@doctor_required
def get_appointments():
    # get_jwt_identity() now returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    # Only show future appointments (from now onwards)
    now = datetime.now()
    current_time = now.time()
    today = date.today()
    
    appointments = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        or_(
            Appointment.appointment_date > today,
            and_(
                Appointment.appointment_date == today,
                Appointment.appointment_time >= current_time
            )
        )
    ).order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc()).all()
    
    return jsonify([{
        'id': a.id,
        'patient_id': a.patient_id,
        'patient_name': a.patient.name if a.patient else 'Unknown',
        'contact': a.patient.contact if a.patient else None,
        'appointment_date': a.appointment_date.isoformat() if a.appointment_date else None,
        'appointment_time': a.appointment_time.isoformat() if a.appointment_time else None,
        'status': a.status,
        'reason': a.reason
    } for a in appointments]), 200

@bp.route('/appointments/<int:appointment_id>/complete', methods=['POST'])
@doctor_required
def complete_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    data = request.get_json()
    
    # Verify the appointment belongs to this doctor
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor or appointment.doctor_id != doctor.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    appointment.status = 'completed'
    appointment.updated_at = datetime.utcnow()  # Explicitly update timestamp
    
    # Format prescription from medicines array if provided
    prescription_text = data.get('prescription', '')
    if data.get('medicines') and isinstance(data['medicines'], list):
        medicine_list = []
        for med in data['medicines']:
            med_str = f"{med.get('name', 'Unknown')} - {med.get('quantity', '')}"
            if med.get('instructions'):
                med_str += f" ({med.get('instructions')})"
            medicine_list.append(med_str)
        if medicine_list:
            prescription_text = '\n'.join(medicine_list)
    
    treatment = Treatment(
        appointment_id=appointment.id,
        diagnosis=data['diagnosis'],
        prescription=prescription_text,
        notes=data.get('notes', ''),
        next_visit_date=datetime.strptime(data['next_visit_date'], '%Y-%m-%d').date() if data.get('next_visit_date') else None
    )
    db.session.add(treatment)
    db.session.commit()
    
    return jsonify({
        'message': 'Appointment marked as completed',
        'appointment_id': appointment.id
    }), 200

@bp.route('/appointments/<int:appointment_id>/accept', methods=['PUT'])
@doctor_required
def accept_appointment(appointment_id):
    """Accept an appointment request"""
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Verify the appointment belongs to this doctor
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor or appointment.doctor_id != doctor.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    appointment.status = 'booked'  # Accept the appointment
    db.session.commit()
    
    # Get patient contact info
    patient_phone = None
    patient_email = None
    if appointment.patient:
        patient_phone = getattr(appointment.patient, 'contact', None)
        if appointment.patient.user:
            patient_email = appointment.patient.user.email
    
    # Return appointment details with patient info
    return jsonify({
        'message': 'Appointment accepted',
        'appointment': {
            'id': appointment.id,
            'patient_name': appointment.patient.name if appointment.patient else 'Unknown',
            'patient_id': appointment.patient.id if appointment.patient else None,
            'patient_gender': getattr(appointment.patient, 'gender', None) if appointment.patient else None,
            'patient_phone': patient_phone,
            'patient_email': patient_email,
            'appointment_date': appointment.appointment_date.isoformat() if appointment.appointment_date else None,
            'appointment_time': appointment.appointment_time.isoformat() if appointment.appointment_time else None,
            'reason': appointment.reason,
            'status': appointment.status
        }
    }), 200

@bp.route('/appointments/<int:appointment_id>/reject', methods=['PUT'])
@doctor_required
def reject_appointment(appointment_id):
    """Reject an appointment request"""
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Verify the appointment belongs to this doctor
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor or appointment.doctor_id != doctor.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    appointment.status = 'rejected'
    db.session.commit()
    
    return jsonify({
        'message': 'Appointment rejected',
        'appointment': {
            'id': appointment.id,
            'status': appointment.status
        }
    }), 200

@bp.route('/availability', methods=['GET', 'POST'])
@doctor_required
def manage_availability():
    # get_jwt_identity() now returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    if request.method == 'GET':
        # Get availability for next 7 days
        today = date.today()
        next_7_days = [today + timedelta(days=i) for i in range(7)]
        
        availability_list = []
        for day_date in next_7_days:
            day_availability = DoctorAvailability.query.filter_by(
                doctor_id=doctor.id,
                date=day_date
            ).first()
            
            if day_availability:
                availability_list.append({
                    'date': day_date.isoformat(),
                    'day_of_week': day_availability.day_of_week,
                    'time_from': day_availability.time_from.isoformat() if day_availability.time_from else None,
                    'time_to': day_availability.time_to.isoformat() if day_availability.time_to else None,
                    'is_available': day_availability.is_available
                })
            else:
                # Return default unavailable if no availability set
                availability_list.append({
                    'date': day_date.isoformat(),
                    'day_of_week': day_date.strftime('%A'),
                    'time_from': None,
                    'time_to': None,
                    'is_available': False
                })
        
        return jsonify(availability_list), 200
    
    elif request.method == 'POST':
        # Set availability for a specific date
        data = request.get_json()
        
        # Check if availability already exists for this date
        avail_date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        existing = DoctorAvailability.query.filter_by(
            doctor_id=doctor.id,
            date=avail_date
        ).first()
        
        if existing:
            # Update existing
            existing.day_of_week = data.get('day_of_week', existing.day_of_week)
            existing.time_from = datetime.strptime(data['time_from'], '%H:%M').time()
            existing.time_to = datetime.strptime(data['time_to'], '%H:%M').time()
            existing.is_available = data.get('is_available', True)
        else:
            # Create new
            availability = DoctorAvailability(
                doctor_id=doctor.id,
                day_of_week=data.get('day_of_week'),
                date=avail_date,
                time_from=datetime.strptime(data['time_from'], '%H:%M').time(),
                time_to=datetime.strptime(data['time_to'], '%H:%M').time(),
                is_available=data.get('is_available', True)
            )
            db.session.add(availability)
        
        db.session.commit()
        
        # Invalidate cache for doctor availability and search endpoints
        cache.clear()
        
        return jsonify({'message': 'Availability set successfully'}), 201

@bp.route('/profile', methods=['GET', 'PUT'])
@doctor_required
def doctor_profile():
    # get_jwt_identity() returns string user_id, not a dict
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    if request.method == 'GET':
        return jsonify({
            'id': doctor.id,
            'name': doctor.name,
            'specialization': doctor.specialization,
            'contact': doctor.contact,
            'location': getattr(doctor, 'location', ''),
            'experience_years': doctor.experience_years,
            'consultation_fee': doctor.consultation_fee,
            'availability_schedule': getattr(doctor, 'availability_schedule', ''),
            'photo_url': getattr(doctor, 'photo_url', None),
            'email': doctor.user.email
        }), 200
    
    elif request.method == 'PUT':
        data = request.get_json()
        
        if 'name' in data:
            doctor.name = data['name'].strip()
        if 'specialization' in data:
            doctor.specialization = data['specialization'].strip()
        if 'contact' in data:
            doctor.contact = data['contact'].strip() if data['contact'] else None
        if 'location' in data:
            doctor.location = data['location'].strip() if data['location'] else None
        if 'experience_years' in data:
            doctor.experience_years = int(data['experience_years']) if data['experience_years'] else 0
        if 'consultation_fee' in data:
            doctor.consultation_fee = float(data['consultation_fee']) if data['consultation_fee'] else 0.0
        if 'availability_schedule' in data:
            doctor.availability_schedule = data['availability_schedule'].strip() if data['availability_schedule'] else None
        if 'photo_url' in data:
            doctor.photo_url = data['photo_url'] if data['photo_url'] else None
        
        db.session.commit()
        return jsonify({
            'message': 'Profile updated successfully',
            'doctor': {
                'id': doctor.id,
                'name': doctor.name,
                'specialization': doctor.specialization,
                'contact': doctor.contact,
                'location': getattr(doctor, 'location', ''),
                'experience_years': doctor.experience_years,
                'consultation_fee': doctor.consultation_fee,
                'availability_schedule': getattr(doctor, 'availability_schedule', ''),
                'photo_url': getattr(doctor, 'photo_url', None)
            }
        }), 200

@bp.route('/patients', methods=['GET'])
@doctor_required
def get_doctor_patients():
    """Get all patients who have booked appointments with the logged-in doctor"""
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    # Get unique patients who have appointments with this doctor
    # Get distinct patient IDs who have appointments with this doctor
    patient_ids = db.session.query(
        Appointment.patient_id
    ).filter(
        Appointment.doctor_id == doctor.id
    ).distinct().all()
    
    patient_ids_list = [pid[0] for pid in patient_ids]
    
    if not patient_ids_list:
        return jsonify([]), 200
    
    # Get patient details and appointment counts
    patients_query = db.session.query(
        Patient.id,
        Patient.name,
        Patient.age,
        Patient.gender,
        Patient.contact,
        Patient.blood_group,
        Patient.address,
        func.count(Appointment.id).label('appointment_count')
    ).join(
        Appointment, Patient.id == Appointment.patient_id
    ).filter(
        Patient.id.in_(patient_ids_list),
        Appointment.doctor_id == doctor.id
    ).group_by(
        Patient.id, Patient.name, Patient.age, Patient.gender, 
        Patient.contact, Patient.blood_group, Patient.address
    ).order_by(Patient.name).all()
    
    patients_list = []
    for p in patients_query:
        patients_list.append({
            'id': p.id,
            'name': p.name,
            'age': p.age,
            'gender': p.gender or 'Not specified',
            'contact': p.contact or 'Not available',
            'bloodGroup': p.blood_group or 'Not specified',
            'address': p.address or 'Not available',
            'appointment_count': p.appointment_count
        })
    
    return jsonify(patients_list), 200

@bp.route('/patients/<int:patient_id>/history', methods=['GET'])
@doctor_required
def get_patient_history(patient_id):
    """Get treatment history for a specific patient, only for appointments with the logged-in doctor"""
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    # Get appointments for this patient with this doctor
    appointments = Appointment.query.filter_by(
        patient_id=patient_id,
        doctor_id=doctor.id,
        status='completed'
    ).order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc()).all()
    
    return jsonify([{
        'id': a.id,
        'date': a.appointment_date.isoformat() if a.appointment_date else None,
        'time': a.appointment_time.strftime('%I:%M %p') if a.appointment_time else None,
        'diagnosis': a.treatment.diagnosis if a.treatment and a.treatment.diagnosis else 'No diagnosis recorded',
        'prescription': a.treatment.prescription if a.treatment and a.treatment.prescription else None,
        'notes': a.treatment.notes if a.treatment and a.treatment.notes else None,
        'reason': a.reason or 'General Consultation'
    } for a in appointments]), 200

@bp.route('/documents', methods=['GET'])
@doctor_required
def get_completed_appointments():
    """Get all completed appointments with treatments for the logged-in doctor"""
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    # Get all completed appointments with this doctor
    appointments = Appointment.query.filter_by(
        doctor_id=doctor.id,
        status='completed'
    ).order_by(Appointment.appointment_date.desc(), Appointment.appointment_time.desc()).all()
    
    documents_list = []
    for a in appointments:
        treatment = a.treatment
        # Parse prescription if it exists
        medicines = []
        if treatment and treatment.prescription:
            # Parse prescription text (format: "Medicine Name - Quantity (Instructions)")
            prescription_lines = treatment.prescription.split('\n')
            for line in prescription_lines:
                if line.strip():
                    # Try to parse the prescription format
                    parts = line.split(' - ')
                    if len(parts) >= 2:
                        med_name = parts[0].strip()
                        rest = parts[1].strip()
                        # Extract quantity and instructions
                        if '(' in rest:
                            quantity = rest.split('(')[0].strip()
                            instructions = rest.split('(')[1].replace(')', '').strip()
                        else:
                            quantity = rest
                            instructions = ''
                        medicines.append({
                            'name': med_name,
                            'amount': quantity,
                            'instructions': instructions
                        })
                    else:
                        medicines.append({
                            'name': line.strip(),
                            'amount': '',
                            'instructions': ''
                        })
        
        documents_list.append({
            'id': a.id,
            'appointment_id': a.id,
            'patient_id': a.patient_id,
            'patient_name': a.patient.name,
            'date': a.appointment_date.isoformat() if a.appointment_date else None,
            'time': a.appointment_time.strftime('%I:%M %p') if a.appointment_time else None,
            'diagnosis': treatment.diagnosis if treatment else None,
            'treatment_notes': treatment.notes if treatment else None,
            'prescription': treatment.prescription if treatment else None,
            'medicines': medicines,
            'next_visit_date': treatment.next_visit_date.isoformat() if treatment and treatment.next_visit_date else None,
            'reason': a.reason or 'General Consultation'
        })
    
    return jsonify(documents_list), 200

@bp.route('/documents/<int:appointment_id>', methods=['PUT'])
@doctor_required
def update_document(appointment_id):
    """Update treatment/prescription for a completed appointment"""
    user_id = get_jwt_identity()
    user_id_int = int(user_id) if isinstance(user_id, str) and user_id.isdigit() else user_id
    doctor = Doctor.query.filter_by(user_id=user_id_int).first()
    
    if not doctor:
        return jsonify({'error': 'Doctor profile not found'}), 404
    
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Verify the appointment belongs to this doctor and is completed
    if appointment.doctor_id != doctor.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    if appointment.status != 'completed':
        return jsonify({'error': 'Appointment must be completed to update documents'}), 400
    
    data = request.get_json()
    
    # Get or create treatment
    treatment = appointment.treatment
    if not treatment:
        treatment = Treatment(appointment_id=appointment.id)
        db.session.add(treatment)
    
    # Update diagnosis
    if 'diagnosis' in data:
        treatment.diagnosis = data['diagnosis']
    
    # Update notes
    if 'treatment_notes' in data or 'notes' in data:
        treatment.notes = data.get('treatment_notes') or data.get('notes', '')
    
    # Update prescription from medicines array
    if 'medicines' in data and data['medicines']:
        medicine_list = []
        for med in data['medicines']:
            line = f"{med.get('name', '')} - {med.get('amount', '')}"
            if med.get('instructions'):
                line += f" ({med.get('instructions')})"
            medicine_list.append(line)
        treatment.prescription = '\n'.join(medicine_list)
    elif 'prescription' in data:
        treatment.prescription = data['prescription']
    
    # Update next visit date
    if 'next_visit_date' in data and data['next_visit_date']:
        treatment.next_visit_date = datetime.strptime(data['next_visit_date'], '%Y-%m-%d').date()
    
    db.session.commit()
    
    return jsonify({'message': 'Document updated successfully'}), 200
