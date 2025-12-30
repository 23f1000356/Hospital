import os
import sys
from datetime import timedelta, datetime, date
from celery.schedules import crontab
from flask_mail import Message
import csv
import io

sys.path.insert(0, os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///hospital.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)

    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')

    CACHE_TYPE = 'redis'
    CACHE_REDIS_URL = REDIS_URL
    CACHE_DEFAULT_TIMEOUT = 600

    # Celery configuration (new format for Celery 5.x - lowercase, no CELERY_ prefix)
    # Use separate Redis databases for broker and result backend
    # Database 1 for broker (task queue)
    broker_url = REDIS_URL.rsplit('/', 1)[0] + '/1'
    # Database 2 for result backend (task results)
    result_backend = REDIS_URL.rsplit('/', 1)[0] + '/2'

    #########################EMAIL#################################################
    # Email configuration - Use environment variables for security (recommended)
    # Set MAIL_PASSWORD as an App Password from Google Account (not your regular password!)
    # To use environment variables: Set MAIL_USERNAME and MAIL_PASSWORD in your system or .env file
    MAIL_SERVER = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.getenv('MAIL_PORT', 465))
    MAIL_USE_TLS = False
    MAIL_USE_SSL = True
    MAIL_USERNAME = os.getenv('MAIL_USERNAME', 'royvishakha10@gmail.com')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD', 'mimxqctuiglbhovh')  # App Password for royvishakha10@gmail.com
    MAIL_DEFAULT_SENDER = os.getenv('MAIL_DEFAULT_SENDER', 'royvishakha10@gmail.com')

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

class DefaultConfig(DevelopmentConfig):
    pass

# Create Flask app
from app import create_app, mail

app = create_app()
app.app_context().push()

from worker import celery


def send_email(to, subject, body, html_body=None, attachments=None):
    """
    Send an email using Flask-Mail
    
    Args:
        to: Recipient email address
        subject: Email subject
        body: Plain text email body
        html_body: Optional HTML email body
        attachments: Optional list of attachments (list of tuples: (filename, content_type, data))
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    try:
        msg = Message(
            subject=subject,
            recipients=[to],
            body=body,
            html=html_body,
            sender=app.config['MAIL_DEFAULT_SENDER']
        )
        
        # Add attachments if provided
        if attachments:
            for attachment in attachments:
                if isinstance(attachment, tuple) and len(attachment) == 3:
                    filename, content_type, data = attachment
                    msg.attach(filename, content_type, data)
                elif isinstance(attachment, str):
                    # If it's just a file path
                    if os.path.exists(attachment):
                        with open(attachment, 'rb') as f:
                            filename = os.path.basename(attachment)
                            msg.attach(filename, 'text/csv', f.read())
        
        mail.send(msg)
        print(f"Email sent successfully to {to}")
        return True
    except Exception as e:
        print(f"Error sending email to {to}: {str(e)}")
        return False

def send_appointment_reminder(patient_email, patient_name, doctor_name, appointment_date, appointment_time):
    """
    Send appointment reminder email to patient
    
    Args:
        patient_email: Patient's email address
        patient_name: Patient's name
        doctor_name: Doctor's name
        appointment_date: Appointment date
        appointment_time: Appointment time
    
    Returns:
        bool: True if email sent successfully
    """
    subject = f"Appointment Reminder - {appointment_date}"
    
    body = f"""
Dear {patient_name},

This is a reminder that you have an appointment scheduled:

Doctor: {doctor_name}
Date: {appointment_date}
Time: {appointment_time}

Please make sure to arrive on time for your appointment.

If you need to reschedule or cancel, please contact us as soon as possible.

Best regards,
MedCare Health System
"""
    
    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #2c3e50;">Appointment Reminder</h2>
            <p>Dear {patient_name},</p>
            <p>This is a reminder that you have an appointment scheduled:</p>
            <div style="background-color: #f4f4f4; padding: 15px; border-radius: 5px; margin: 20px 0;">
                <p><strong>Doctor:</strong> {doctor_name}</p>
                <p><strong>Date:</strong> {appointment_date}</p>
                <p><strong>Time:</strong> {appointment_time}</p>
            </div>
            <p>Please make sure to arrive on time for your appointment.</p>
            <p>If you need to reschedule or cancel, please contact us as soon as possible.</p>
            <p>Best regards,<br>MedCare Health System</p>
        </div>
    </body>
    </html>
    """
    
    return send_email(patient_email, subject, body, html_body)

def send_monthly_report(doctor_email, doctor_name, report_html):
    """
    Send monthly activity report to doctor
    
    Args:
        doctor_email: Doctor's email address
        doctor_name: Doctor's name
        report_html: HTML content of the monthly report
    
    Returns:
        bool: True if email sent successfully
    """
    subject = f"Monthly Activity Report - {doctor_name}"
    
    body = f"""
Dear Dr. {doctor_name},

Please find attached your monthly activity report.

This report includes:
- All appointments completed this month
- Diagnosis provided
- Treatments suggested
- Patient statistics

Please review the attached HTML report for detailed information.

Best regards,
MedCare Health System
"""
    
    return send_email(doctor_email, subject, body, report_html)

def send_csv_export_notification(patient_email, patient_name, csv_file_path=None, download_url=None):
    """
    Send notification when CSV export is ready, with CSV file attached
    
    Args:
        patient_email: Patient's email address
        patient_name: Patient's name
        csv_file_path: Path to the CSV file to attach
        download_url: Optional download URL for the CSV file (if not attaching file)
    
    Returns:
        bool: True if email sent successfully
    """
    subject = "Your Treatment History Export is Ready"
    
    body = f"""
Dear {patient_name},

Your treatment history has been exported to CSV format.

"""
    
    if csv_file_path:
        body += "The CSV file is attached to this email.\n\n"
    elif download_url:
        body += f"Download your CSV file here: {download_url}\n\n"
    else:
        body += "Please check your dashboard to download the CSV file.\n\n"
    
    body += """
The CSV file contains:
- User ID and username
- Consulting doctor information
- Appointment dates
- Diagnosis provided
- Treatments given
- Next visit suggestions

Best regards,
MedCare Health System
"""
    
    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #2c3e50;">Treatment History Export Ready</h2>
            <p>Dear {patient_name},</p>
            <p>Your treatment history has been exported to CSV format.</p>
            """
    
    if csv_file_path:
        html_body += """
            <p><strong>The CSV file is attached to this email.</strong> Please check your email attachments.</p>
        """
    elif download_url:
        html_body += f"""
            <div style="text-align: center; margin: 30px 0;">
                <a href="{download_url}" style="background-color: #3498db; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">
                    Download CSV File
                </a>
            </div>
        """
    else:
        html_body += """
            <p>Please check your dashboard to download the CSV file.</p>
        """
    
    html_body += """
            <p>The CSV file contains:</p>
            <ul>
                <li>User ID and username</li>
                <li>Consulting doctor information</li>
                <li>Appointment dates</li>
                <li>Diagnosis provided</li>
                <li>Treatments given</li>
                <li>Next visit suggestions</li>
            </ul>
            <p>Best regards,<br>MedCare Health System</p>
        </div>
    </body>
    </html>
    """
    
    # Attach CSV file if provided
    attachments = None
    if csv_file_path and os.path.exists(csv_file_path):
        attachments = [csv_file_path]
    
    return send_email(patient_email, subject, body, html_body, attachments=attachments)
# celery tasks

@celery.task(name='app.tasks.reminder_tasks.send_daily_reminders')
def send_daily_reminders():
    """
    Send daily appointment reminders to patients who have appointments scheduled for today.
    This task runs daily at 17:33 (5:33 PM) as configured in Celery Beat schedule.
    """
    try:
        from app.models import Appointment, Patient, User
        from sqlalchemy import and_
        
        today = date.today()
        
        # Find all appointments scheduled for today with status 'booked' or 'scheduled'
        appointments = Appointment.query.filter(
            and_(
                Appointment.appointment_date == today,
                Appointment.status.in_(['booked', 'scheduled'])
            )
        ).all()
        
        print(f"Found {len(appointments)} appointments scheduled for today")
        
        sent_count = 0
        failed_count = 0
        
        for appointment in appointments:
            try:
                # Get patient information
                patient = Patient.query.get(appointment.patient_id)
                if not patient or not patient.user:
                    print(f"Patient not found for appointment {appointment.id}")
                    failed_count += 1
                    continue
                
                patient_email = patient.user.email
                patient_name = patient.name
                doctor_name = appointment.doctor.name if appointment.doctor else "Doctor"
                
                # Format date and time
                appointment_date_str = appointment.appointment_date.strftime('%B %d, %Y')
                appointment_time_str = appointment.appointment_time.strftime('%I:%M %p') if appointment.appointment_time else "Not specified"
                
                # Send reminder email
                success = send_appointment_reminder(
                    patient_email=patient_email,
                    patient_name=patient_name,
                    doctor_name=doctor_name,
                    appointment_date=appointment_date_str,
                    appointment_time=appointment_time_str
                )
                
                if success:
                    sent_count += 1
                    print(f"Reminder sent to {patient_email} for appointment on {appointment_date_str}")
                else:
                    failed_count += 1
                    print(f"Failed to send reminder to {patient_email}")
                    
            except Exception as e:
                print(f"Error processing appointment {appointment.id}: {str(e)}")
                failed_count += 1
        
        print(f"Daily reminders completed: {sent_count} sent, {failed_count} failed")
        return {
            'status': 'completed',
            'sent': sent_count,
            'failed': failed_count,
            'total': len(appointments)
        }
        
    except Exception as e:
        print(f"Error in send_daily_reminders task: {str(e)}")
        return {
            'status': 'error',
            'error': str(e)
        }

@celery.task(name='app.tasks.report_tasks.send_monthly_reports')
def send_monthly_reports():
    """
    Generate and send monthly activity reports to all doctors.
    This task runs daily at 18:12 (6:12 PM), but logic inside checks if it's the 1st of month (configured in Celery Beat schedule).
    """
    try:
        from app.models import Doctor, Appointment, Treatment, User
        from sqlalchemy import func, and_
        import calendar
        
        # Get the previous month
        today = date.today()
        if today.day == 1:
            # If it's the first day, generate report for previous month
            if today.month == 1:
                report_month = 12
                report_year = today.year - 1
            else:
                report_month = today.month - 1
                report_year = today.year
        else:
            # Otherwise, use current month (shouldn't happen, but just in case)
            report_month = today.month
            report_year = today.year
        
        # Calculate date range for the month
        first_day = date(report_year, report_month, 1)
        if report_month == 12:
            last_day = date(report_year + 1, 1, 1) - timedelta(days=1)
        else:
            last_day = date(report_year, report_month + 1, 1) - timedelta(days=1)
        
        print(f"Generating monthly reports for {calendar.month_name[report_month]} {report_year}")
        
        # Get all active doctors
        doctors = Doctor.query.join(User).filter(User.is_active == True).all()
        
        sent_count = 0
        failed_count = 0
        
        for doctor in doctors:
            try:
                # Get all appointments for this doctor in the report month
                appointments = Appointment.query.filter(
                    Appointment.doctor_id == doctor.id,
                    Appointment.appointment_date >= first_day,
                    Appointment.appointment_date <= last_day
                ).order_by(Appointment.appointment_date.desc()).all()
                
                # Prepare appointment data
                appointments_data = []
                for apt in appointments:
                    treatment = apt.treatment
                    appointments_data.append({
                        'id': apt.id,
                        'patient_id': apt.patient_id,
                        'patient_name': apt.patient.name if apt.patient else 'Unknown',
                        'date': apt.appointment_date.strftime('%B %d, %Y') if apt.appointment_date else 'N/A',
                        'time': apt.appointment_time.strftime('%I:%M %p') if apt.appointment_time else 'N/A',
                        'status': apt.status,
                        'diagnosis': treatment.diagnosis if treatment and treatment.diagnosis else 'No diagnosis',
                        'prescription': treatment.prescription if treatment and treatment.prescription else None,
                        'notes': treatment.notes if treatment and treatment.notes else None
                    })
                
                # Generate HTML report
                report_html = generate_monthly_report_html(
                    doctor=doctor,
                    appointments_data=appointments_data,
                    month=report_month,
                    year=report_year
                )
                
                # Send email to doctor
                doctor_email = doctor.user.email
                success = send_monthly_report(
                    doctor_email=doctor_email,
                    doctor_name=doctor.name,
                    report_html=report_html
                )
                
                if success:
                    sent_count += 1
                    print(f"Monthly report sent to {doctor_email}")
                else:
                    failed_count += 1
                    print(f"Failed to send monthly report to {doctor_email}")
                    
            except Exception as e:
                print(f"Error generating report for doctor {doctor.id}: {str(e)}")
                failed_count += 1
        
        print(f"Monthly reports completed: {sent_count} sent, {failed_count} failed")
        return {
            'status': 'completed',
            'sent': sent_count,
            'failed': failed_count,
            'total': len(doctors),
            'month': calendar.month_name[report_month],
            'year': report_year
        }
        
    except Exception as e:
        print(f"Error in send_monthly_reports task: {str(e)}")
        return {
            'status': 'error',
            'error': str(e)
        }

def generate_monthly_report_html(doctor, appointments_data, month, year):
    """Generate HTML report for doctor's monthly activity"""
    import calendar
    month_name = calendar.month_name[month]
    total_appointments = len(appointments_data)
    completed_appointments = len([a for a in appointments_data if a.get('status') == 'completed'])
    
    # Count unique diagnoses
    diagnoses = {}
    for apt in appointments_data:
        if apt.get('diagnosis'):
            diag = apt['diagnosis']
            diagnoses[diag] = diagnoses.get(diag, 0) + 1
    
    # Count unique patients
    unique_patients = len(set([a.get('patient_id') for a in appointments_data if a.get('patient_id')]))
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 900px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 10px;
                margin-bottom: 30px;
            }}
            .header h1 {{
                margin: 0;
                font-size: 28px;
            }}
            .header p {{
                margin: 10px 0 0 0;
                opacity: 0.9;
            }}
            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }}
            .stat-card {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 8px;
                border-left: 4px solid #667eea;
            }}
            .stat-card h3 {{
                margin: 0 0 10px 0;
                color: #667eea;
                font-size: 14px;
                text-transform: uppercase;
            }}
            .stat-card .number {{
                font-size: 32px;
                font-weight: bold;
                color: #333;
            }}
            .section {{
                margin-bottom: 30px;
            }}
            .section h2 {{
                color: #667eea;
                border-bottom: 2px solid #667eea;
                padding-bottom: 10px;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 15px;
            }}
            th, td {{
                padding: 12px;
                text-align: left;
                border-bottom: 1px solid #ddd;
            }}
            th {{
                background-color: #667eea;
                color: white;
            }}
            tr:hover {{
                background-color: #f5f5f5;
            }}
            .diagnosis-item {{
                background: #e8f4f8;
                padding: 10px;
                margin: 5px 0;
                border-radius: 5px;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Monthly Activity Report</h1>
            <p>Dr. {doctor.name} - {month_name} {year}</p>
        </div>
        
        <div class="stats-grid">
            <div class="stat-card">
                <h3>Total Appointments</h3>
                <div class="number">{total_appointments}</div>
            </div>
            <div class="stat-card">
                <h3>Completed</h3>
                <div class="number">{completed_appointments}</div>
            </div>
            <div class="stat-card">
                <h3>Unique Patients</h3>
                <div class="number">{unique_patients}</div>
            </div>
            <div class="stat-card">
                <h3>Specialization</h3>
                <div class="number" style="font-size: 18px;">{doctor.specialization}</div>
            </div>
        </div>
        
        <div class="section">
            <h2>Appointment Details</h2>
            <table>
                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Patient</th>
                        <th>Time</th>
                        <th>Status</th>
                        <th>Diagnosis</th>
                    </tr>
                </thead>
                <tbody>
    """
    
    for apt in appointments_data:
        apt_date = apt.get('date', 'N/A')
        patient_name = apt.get('patient_name', 'N/A')
        apt_time = apt.get('time', 'N/A')
        status = apt.get('status', 'N/A')
        diagnosis = apt.get('diagnosis', 'No diagnosis recorded')
        
        html += f"""
                    <tr>
                        <td>{apt_date}</td>
                        <td>{patient_name}</td>
                        <td>{apt_time}</td>
                        <td>{status}</td>
                        <td>{diagnosis[:50]}{'...' if len(diagnosis) > 50 else ''}</td>
                    </tr>
        """
    
    html += """
                </tbody>
            </table>
        </div>
    """
    
    if diagnoses:
        html += """
        <div class="section">
            <h2>Diagnosis Summary</h2>
        """
        for diag, count in sorted(diagnoses.items(), key=lambda x: x[1], reverse=True):
            html += f"""
            <div class="diagnosis-item">
                <strong>{diag}</strong> - {count} appointment(s)
            </div>
            """
        html += """
        </div>
        """
    
    html += """
        <div style="margin-top: 40px; padding-top: 20px; border-top: 2px solid #ddd; text-align: center; color: #666;">
            <p>Generated by MedCare Health System</p>
            <p>This is an automated monthly report</p>
        </div>
    </body>
    </html>
    """
    
    return html

@celery.task(name='app.tasks.export_tasks.export_patient_treatment_csv')
def export_patient_treatment_csv(patient_id, patient_email, patient_name):
    """
    Export patient treatment history to CSV format
    
    Args:
        patient_id: Patient ID
        patient_email: Patient email address
        patient_name: Patient name
    
    Returns:
        dict: Status and file path or error message
    """
    try:
        from app.models import Appointment, Treatment, Patient, Doctor, User
        
        # Get all completed appointments for this patient
        appointments = Appointment.query.filter_by(
            patient_id=patient_id,
            status='completed'
        ).order_by(Appointment.appointment_date.desc()).all()
        
        if not appointments:
            # Send notification that no data is available
            send_csv_export_notification(
                patient_email=patient_email,
                patient_name=patient_name,
                csv_file_path=None,
                download_url=None
            )
            return {
                'status': 'completed',
                'message': 'No treatment history found',
                'file_path': None
            }
        
        # Create CSV content
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow([
            'User ID',
            'Username',
            'Consulting Doctor',
            'Doctor Specialization',
            'Appointment Date',
            'Appointment Time',
            'Diagnosis',
            'Treatment/Prescription',
            'Treatment Notes',
            'Next Visit Date',
            'Appointment Status'
        ])
        
        # Get patient user info
        patient = Patient.query.get(patient_id)
        user_id = patient.user_id if patient and patient.user else None
        username = patient.user.email if patient and patient.user else 'N/A'
        
        # Write data rows
        for appointment in appointments:
            treatment = appointment.treatment
            doctor = appointment.doctor
            
            writer.writerow([
                user_id or 'N/A',
                username,
                doctor.name if doctor else 'N/A',
                doctor.specialization if doctor else 'N/A',
                appointment.appointment_date.strftime('%Y-%m-%d') if appointment.appointment_date else 'N/A',
                appointment.appointment_time.strftime('%H:%M:%S') if appointment.appointment_time else 'N/A',
                treatment.diagnosis if treatment and treatment.diagnosis else 'No diagnosis',
                treatment.prescription if treatment and treatment.prescription else 'No prescription',
                treatment.notes if treatment and treatment.notes else 'No notes',
                treatment.next_visit_date.strftime('%Y-%m-%d') if treatment and treatment.next_visit_date else 'Not scheduled',
                appointment.status or 'completed'
            ])
        
        csv_content = output.getvalue()
        output.close()
        
        # Save CSV file
        export_dir = os.path.join(os.getcwd(), 'exports')
        os.makedirs(export_dir, exist_ok=True)
        
        # Create filename with patient name (sanitize for filesystem)
        # Replace spaces and special characters with underscores
        safe_patient_name = patient_name.replace(' ', '_').replace('/', '_').replace('\\', '_')
        safe_patient_name = ''.join(c for c in safe_patient_name if c.isalnum() or c in ('_', '-'))
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{safe_patient_name}_treatment_history_{timestamp}.csv"
        file_path = os.path.join(export_dir, filename)
        
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            f.write(csv_content)
        
        print(f"CSV export created: {file_path}")
        
        # Send notification email with CSV file attached
        send_csv_export_notification(
            patient_email=patient_email,
            patient_name=patient_name,
            csv_file_path=file_path,  # Attach the CSV file to the email
            download_url=None
        )
        
        return {
            'status': 'completed',
            'message': 'CSV export generated successfully',
            'file_path': file_path,
            'filename': filename
        }
        
    except Exception as e:
        print(f"Error in export_patient_treatment_csv task: {str(e)}")
        return {
            'status': 'error',
            'error': str(e)
        }

@celery.task(name='app.tasks.export_tasks.send_weekly_csv_exports')
def send_weekly_csv_exports():
    """
    Send weekly CSV export notifications/backups to all active patients.
    This task runs daily at 17:35 (5:35 PM) as configured in Celery Beat schedule.
    """
    try:
        from app.models import Patient, User
        
        # Get all active patients
        patients = Patient.query.join(User).filter(User.is_active == True).all()
        
        print(f"Starting weekly CSV export for {len(patients)} patients")
        
        sent_count = 0
        failed_count = 0
        
        for patient in patients:
            try:
                patient_email = patient.user.email if patient.user else None
                patient_name = patient.name
                
                if not patient_email:
                    print(f"Skipping patient {patient.id}: No email address")
                    failed_count += 1
                    continue
                
                # Trigger CSV export for this patient
                export_patient_treatment_csv.delay(
                    patient_id=patient.id,
                    patient_email=patient_email,
                    patient_name=patient_name
                )
                
                sent_count += 1
                print(f"CSV export queued for {patient_email}")
                
            except Exception as e:
                print(f"Error queuing CSV export for patient {patient.id}: {str(e)}")
                failed_count += 1
        
        print(f"Weekly CSV exports completed: {sent_count} queued, {failed_count} failed")
        
        return {
            'status': 'completed',
            'sent': sent_count,
            'failed': failed_count
        }
        
    except Exception as e:
        print(f"Error in send_weekly_csv_exports task: {str(e)}")
        return {
            'status': 'error',
            'error': str(e)
        }

# ============================================================================
# CELERY BEAT SCHEDULE SETUP
# ============================================================================

@celery.on_after_finalize.connect
def setup_periodic_tasks(sender, **kwargs):
    """Setup periodic tasks for Celery Beat - All tasks run daily at specified times"""
    # 1. Daily appointment reminders at 18:11
    # Sends reminders to patients with appointments scheduled for today
    sender.add_periodic_task(
        crontab(hour=18, minute=11),
        send_daily_reminders.s(),
        name='send-daily-reminders'
    )
    
    # 2. Monthly reports at 18:12 (runs daily, but logic inside checks if it's the 1st of month)
    # Sends monthly activity reports to all doctors
    sender.add_periodic_task(
        crontab(hour=18, minute=12),
        send_monthly_reports.s(),
        name='send-monthly-reports'
    )
    
    # 3. CSV export backup at 18:13 (runs daily)
    # Sends CSV export notifications/backups to all patients
    # Note: Individual CSV exports are still triggered on-demand by patients
    sender.add_periodic_task(
        crontab(hour=18, minute=13),
        send_weekly_csv_exports.s(),
        name='send-weekly-csv-exports'
    )

if __name__ == '__main__':
    # Use PORT environment variable if available (for Render, Heroku, etc.)
    port = int(os.environ.get('PORT', 5000))
    # Disable debug mode in production
    debug = os.environ.get('FLASK_ENV') != 'production'
    app.run(host='0.0.0.0', port=port, debug=debug)
