from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db, cache
from app.models import Appointment, Doctor, Patient, DoctorAvailability
from datetime import datetime, date, time, timedelta
from sqlalchemy import func

bp = Blueprint('appointment', __name__, url_prefix='/api/appointments')

@bp.route('/', methods=['POST'])
@jwt_required()
def create_appointment():
    try:
        current_user = get_jwt_identity()
        data = request.get_json()
        
        # Debug: Log incoming request
        print(f"Incoming appointment request: {data}")
        print(f"Current user: {current_user}")

        # Validate required fields
        if not data or not isinstance(data, dict):
            return jsonify({'error': 'Invalid request body'}), 400
            
        if not data.get('doctor_id'):
            return jsonify({'error': 'Missing required field: doctor_id'}), 400
        if not data.get('appointment_date'):
            return jsonify({'error': 'Missing required field: appointment_date'}), 400
        if not data.get('appointment_time'):
            return jsonify({'error': 'Missing required field: appointment_time'}), 400

        try:
            appointment_date = datetime.strptime(data['appointment_date'], '%Y-%m-%d').date()
            appointment_time = datetime.strptime(data['appointment_time'], '%H:%M').time()
        except ValueError as e:
            return jsonify({'error': f'Invalid date or time format. Expected YYYY-MM-DD and HH:MM. Error: {str(e)}'}), 400

        # Validate that appointment is in the future (not in the past)
        now = datetime.now()
        today = now.date()
        current_time = now.time()
        
        # Check if appointment date is in the past
        if appointment_date < today:
            return jsonify({'error': 'Cannot book appointments in the past. Please select a future date.'}), 400
        
        # Check if appointment is today but time is in the past
        if appointment_date == today and appointment_time < current_time:
            return jsonify({
                'error': f'Cannot book appointments in the past. Current time is {current_time.strftime("%I:%M %p")}. Please select a future time slot.'
            }), 400

        # get_jwt_identity() returns string user_id, not a dict
        user_id = int(current_user) if isinstance(current_user, str) and current_user.isdigit() else current_user
        patient = Patient.query.filter_by(user_id=user_id).first()
        
        if not patient:
            return jsonify({'error': 'Patient record not found. Please contact support.'}), 404

        # Check if patient already has an appointment at the same date and time (regardless of doctor)
        existing_patient_appointment = Appointment.query.filter_by(
            patient_id=patient.id,
            appointment_date=appointment_date,
            appointment_time=appointment_time
        ).filter(Appointment.status != 'cancelled').first()

        if existing_patient_appointment:
            # Get the doctor name for the existing appointment
            existing_doctor = Doctor.query.get(existing_patient_appointment.doctor_id)
            doctor_name = existing_doctor.name if existing_doctor else 'another doctor'
            return jsonify({
                'error': f'You already have an appointment with {doctor_name} at {appointment_time.strftime("%I:%M %p")} on {appointment_date.strftime("%B %d, %Y")}. Please choose a different time slot.'
            }), 409

        # Check for duplicate appointments (same doctor, date, and exact time)
        existing_doctor_appointment = Appointment.query.filter_by(
            doctor_id=data['doctor_id'],
            appointment_date=appointment_date,
            appointment_time=appointment_time
        ).filter(Appointment.status != 'cancelled').first()

        if existing_doctor_appointment:
            return jsonify({'error': 'This time slot is already booked with this doctor. Please choose another time.'}), 409
        
        # Check for overlapping appointments (same doctor, date, within 1-hour slot)
        # Calculate the hour slot (e.g., 4:04 PM and 4:40 PM both fall in 4:00-5:00 PM slot)
        slot_start_time = appointment_time.replace(minute=0, second=0, microsecond=0)
        slot_end_time = (datetime.combine(appointment_date, slot_start_time) + timedelta(hours=1)).time()
        
        # Find any existing appointments in the same 1-hour slot
        overlapping_appointments = Appointment.query.filter(
            Appointment.doctor_id == data['doctor_id'],
            Appointment.appointment_date == appointment_date,
            Appointment.status != 'cancelled',
            func.time(Appointment.appointment_time) >= slot_start_time,
            func.time(Appointment.appointment_time) < slot_end_time
        ).first()

        if overlapping_appointments:
            existing_time = overlapping_appointments.appointment_time.strftime("%I:%M %p")
            slot_display = slot_start_time.strftime("%I:%M %p")
            next_slot_display = slot_end_time.strftime("%I:%M %p")
            return jsonify({
                'error': f'This time slot ({slot_display} - {next_slot_display}) is already booked. There is an appointment at {existing_time}. Please choose a different time slot.'
            }), 409

        # Verify doctor exists
        doctor = Doctor.query.get(data['doctor_id'])
        if not doctor:
            return jsonify({'error': 'Doctor not found'}), 404

        # Check if doctor has availability set for this date
        doctor_availability = DoctorAvailability.query.filter_by(
            doctor_id=data['doctor_id'],
            date=appointment_date,
            is_available=True
        ).first()

        # If availability is set, validate that the appointment time is within the availability window
        if doctor_availability:
            if appointment_time < doctor_availability.time_from or appointment_time >= doctor_availability.time_to:
                return jsonify({
                    'error': f'Doctor is only available from {doctor_availability.time_from.strftime("%I:%M %p")} to {doctor_availability.time_to.strftime("%I:%M %p")} on this date. Please select a time within this range.'
                }), 400

        # Store disease_category in reason field (Appointment model uses 'reason' field)
        # Frontend sends 'disease_category' but we store it as 'reason'
        disease_category = data.get('disease_category') or data.get('reason', '')
        
        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=data['doctor_id'],
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            reason=disease_category,
            status='booked'
        )

        db.session.add(appointment)
        db.session.commit()

        # Invalidate cache for doctor availability and search endpoints
        try:
            cache.clear()
        except Exception as cache_error:
            # Don't fail appointment creation if cache backend (e.g. Redis) is unavailable
            print(f"Warning: could not clear cache after creating appointment: {cache_error}")

        return jsonify({
            'message': 'Appointment booked successfully',
            'appointment_id': appointment.id
        }), 201
    except Exception as e:
        db.session.rollback()
        print(f"Appointment creation error: {str(e)}")
        return jsonify({'error': f'Failed to book appointment: {str(e)}'}), 500

@bp.route('/<int:appointment_id>/cancel', methods=['PUT'])
@jwt_required()
def cancel_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    appointment.status = 'cancelled'
    appointment.updated_at = datetime.utcnow()  # Explicitly update timestamp
    db.session.commit()

    # Invalidate cache for doctor availability
    try:
        cache.clear()
    except Exception as cache_error:
        # Don't fail appointment cancellation if cache backend (e.g. Redis) is unavailable
        print(f"Warning: could not clear cache after cancelling appointment: {cache_error}")

    return jsonify({'message': 'Appointment cancelled successfully'}), 200

@bp.route('/<int:appointment_id>/reschedule', methods=['PUT'])
@jwt_required()
def reschedule_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    data = request.get_json()

    appointment.appointment_date = datetime.strptime(data['appointment_date'], '%Y-%m-%d').date()
    appointment.appointment_time = datetime.strptime(data['appointment_time'], '%H:%M').time()

    db.session.commit()

    # Invalidate cache for doctor availability
    try:
        cache.clear()
    except Exception as cache_error:
        # Don't fail appointment rescheduling if cache backend (e.g. Redis) is unavailable
        print(f"Warning: could not clear cache after rescheduling appointment: {cache_error}")

    return jsonify({'message': 'Appointment rescheduled successfully'}), 200

@bp.route('/<int:appointment_id>/complete', methods=['PUT'])
@jwt_required()
def complete_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    appointment.status = 'completed'
    appointment.updated_at = datetime.utcnow()  # Explicitly update timestamp
    db.session.commit()

    # Invalidate cache for doctor availability
    try:
        cache.clear()
    except Exception as cache_error:
        # Don't fail appointment completion if cache backend (e.g. Redis) is unavailable
        print(f"Warning: could not clear cache after completing appointment: {cache_error}")

    return jsonify({'message': 'Appointment marked as completed'}), 200

@bp.route('/<int:appointment_id>', methods=['GET'])
@jwt_required()
def get_appointment(appointment_id):
    """Get detailed appointment information"""
    appointment = Appointment.query.get_or_404(appointment_id)
    
    # Format time as HH:MM
    appointment_time_str = appointment.appointment_time.strftime('%H:%M')
    
    return jsonify({
        'id': appointment.id,
        'patient_id': appointment.patient_id,
        'patient_name': appointment.patient.name,
        'patient_age': appointment.patient.age,
        'patient_gender': appointment.patient.gender,
        'patient_contact': appointment.patient.contact,
        'patient_address': appointment.patient.address,
        'doctor_id': appointment.doctor_id,
        'doctor_name': appointment.doctor.name,
        'doctor_specialization': appointment.doctor.specialization,
        'doctor_contact': appointment.doctor.contact,
        'appointment_date': appointment.appointment_date.isoformat(),
        'appointment_time': appointment_time_str,
        'status': appointment.status,
        'reason': appointment.reason or 'Not specified',
        'disease_category': appointment.reason or 'Not specified',  # Map reason to disease_category for frontend
        'created_at': appointment.created_at.isoformat() if appointment.created_at else None,
        'updated_at': appointment.updated_at.isoformat() if appointment.updated_at else None
    }), 200

@bp.route('/available-time-slots', methods=['GET'])
@jwt_required()
def get_available_time_slots():
    """Get available time slots for a doctor on a specific date"""
    doctor_id = request.args.get('doctor_id')
    appointment_date_str = request.args.get('date')
    
    if not doctor_id:
        return jsonify({'error': 'doctor_id is required'}), 400
    if not appointment_date_str:
        return jsonify({'error': 'date is required'}), 400
    
    try:
        appointment_date = datetime.strptime(appointment_date_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'Invalid date format. Expected YYYY-MM-DD'}), 400
    
    # Check if doctor has availability set for this date
    doctor_availability = DoctorAvailability.query.filter_by(
        doctor_id=doctor_id,
        date=appointment_date,
        is_available=True
    ).first()
    
    # Get current date and time to filter out past slots
    now = datetime.now()
    today = now.date()
    current_time = now.time()
    
    # If availability is set, generate time slots within that window
    if doctor_availability:
        time_from = doctor_availability.time_from
        time_to = doctor_availability.time_to
        
        # If appointment is today, start from current time (or availability start, whichever is later)
        if appointment_date == today:
            # Use the later of current_time or time_from
            effective_start = max(time_from, current_time)
            if effective_start >= time_to:
                # No available slots left for today
                return jsonify({
                    'doctor_id': int(doctor_id),
                    'date': appointment_date_str,
                    'availability_set': True,
                    'time_from': time_from.strftime('%H:%M'),
                    'time_to': time_to.strftime('%H:%M'),
                    'available_slots': []
                }), 200
        else:
            effective_start = time_from
        
        # Get all existing appointments for this doctor on this date to exclude booked slots
        existing_appointments = Appointment.query.filter(
            Appointment.doctor_id == doctor_id,
            Appointment.appointment_date == appointment_date,
            Appointment.status != 'cancelled'
        ).all()
        
        # Create a set of booked hour slots (e.g., if appointment is at 4:04 PM, slot 16:00 is booked)
        booked_slots = set()
        for apt in existing_appointments:
            apt_time = apt.appointment_time
            # Round down to the hour (e.g., 4:04 PM -> 4:00 PM slot)
            slot_hour = apt_time.replace(minute=0, second=0, microsecond=0)
            booked_slots.add(slot_hour.strftime('%H:%M'))
        
        # Generate 1-hour time slots within the availability window, excluding booked slots
        available_slots = []
        current_slot = datetime.combine(appointment_date, effective_start)
        end_time = datetime.combine(appointment_date, time_to)
        
        while current_slot < end_time:
            slot_time = current_slot.time()
            slot_str = slot_time.strftime('%H:%M')
            # Only add if this slot is not already booked
            if slot_str not in booked_slots:
                available_slots.append(slot_str)
            current_slot += timedelta(hours=1)
        
        return jsonify({
            'doctor_id': int(doctor_id),
            'date': appointment_date_str,
            'availability_set': True,
            'time_from': time_from.strftime('%H:%M'),
            'time_to': time_to.strftime('%H:%M'),
            'available_slots': available_slots
        }), 200
    else:
        # No availability set - return all standard time slots (9 AM to 9 PM)
        # But filter out past times if appointment is today
        # Get all existing appointments for this doctor on this date to exclude booked slots
        existing_appointments = Appointment.query.filter(
            Appointment.doctor_id == doctor_id,
            Appointment.appointment_date == appointment_date,
            Appointment.status != 'cancelled'
        ).all()
        
        # Create a set of booked hour slots
        booked_slots = set()
        for apt in existing_appointments:
            apt_time = apt.appointment_time
            # Round down to the hour (e.g., 4:04 PM -> 4:00 PM slot)
            slot_hour = apt_time.replace(minute=0, second=0, microsecond=0)
            booked_slots.add(slot_hour.strftime('%H:%M'))
        
        standard_slots = []
        for hour in range(9, 21):  # 9 AM to 8 PM (21:00)
            slot_str = f"{hour:02d}:00"
            slot_time = datetime.strptime(slot_str, '%H:%M').time()
            
            # Skip if this slot is already booked
            if slot_str in booked_slots:
                continue
            
            # If appointment is today, only include future time slots
            if appointment_date == today:
                if slot_time >= current_time:
                    standard_slots.append(slot_str)
            else:
                # Future date - include all slots
                standard_slots.append(slot_str)
        
        return jsonify({
            'doctor_id': int(doctor_id),
            'date': appointment_date_str,
            'availability_set': False,
            'time_from': None,
            'time_to': None,
            'available_slots': standard_slots
        }), 200
