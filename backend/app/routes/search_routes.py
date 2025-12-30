from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db, cache
from app.models import Doctor, Patient, Department, DoctorAvailability
from datetime import date, timedelta

bp = Blueprint('search', __name__, url_prefix='/api/search')

@bp.route('/doctors', methods=['GET'])
@jwt_required()
@cache.cached(timeout=600, query_string=True)
def search_doctors():
    search_query = request.args.get('q', '')
    specialization = request.args.get('specialization', '')

    query = Doctor.query.join(Doctor.user).filter(Doctor.user.has(is_active=True))

    if search_query:
        query = query.filter(Doctor.name.ilike(f'%{search_query}%'))

    if specialization:
        query = query.filter(Doctor.specialization == specialization)

    doctors = query.all()

    return jsonify([{
        'id': d.id,
        'name': d.name,
        'specialization': d.specialization,
        'experience_years': d.experience_years,
        'consultation_fee': d.consultation_fee,
        'contact': d.contact
    } for d in doctors]), 200

@bp.route('/patients', methods=['GET'])
@jwt_required()
@cache.cached(timeout=600, query_string=True)
def search_patients():
    search_query = request.args.get('q', '')

    query = Patient.query.join(Patient.user).filter(Patient.user.has(is_active=True))

    if search_query:
        query = query.filter(
            db.or_(
                Patient.name.ilike(f'%{search_query}%'),
                Patient.contact.ilike(f'%{search_query}%')
            )
        )

    patients = query.all()

    return jsonify([{
        'id': p.id,
        'name': p.name,
        'age': p.age,
        'gender': p.gender,
        'contact': p.contact
    } for p in patients]), 200

@bp.route('/departments', methods=['GET'])
@jwt_required()
@cache.cached(timeout=600)
def get_departments():
    departments = Department.query.all()

    return jsonify([{
        'id': d.id,
        'name': d.name,
        'description': d.description
    } for d in departments]), 200

@bp.route('/doctor-availability', methods=['GET'])
@jwt_required()
@cache.cached(timeout=600, query_string=True)
def get_doctor_availability():
    doctor_id = request.args.get('doctor_id')
    today = date.today()
    end_date = today + timedelta(days=7)

    query = DoctorAvailability.query.filter(
        DoctorAvailability.date >= today,
        DoctorAvailability.date <= end_date,
        DoctorAvailability.is_available == True
    )

    if doctor_id:
        query = query.filter(DoctorAvailability.doctor_id == doctor_id)

    availability = query.all()

    return jsonify([{
        'doctor_id': a.doctor_id,
        'doctor_name': a.doctor.name,
        'date': a.date.isoformat(),
        'day_of_week': a.day_of_week,
        'time_from': a.time_from.isoformat(),
        'time_to': a.time_to.isoformat()
    } for a in availability]), 200
