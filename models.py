# models.py

from datetime import datetime
from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(datetime.timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(datetime.timezone.utc), onupdate=datetime.now(datetime.timezone.utc))

    # Relationships

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Department(db.Model):
    __tablename__ = 'departments'
    id = db.Column(db.Integer, primary_key=True, name='department_id')
    name = db.Column(db.String(100), nullable=False, unique=True, name='department_name')
    description = db.Column(db.Text)
    doctors = db.relationship('Doctor', backref='department')

class Doctor(db.Model):
    __tablename__ = 'doctors'
    id = db.Column(db.Integer, primary_key=True, name='doctor_id')
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False, name='doctor_name')
    specialization = db.Column(db.String(100))
    availability = db.Column(db.Text)
    contact_info = db.Column(db.String(100))
    department_id = db.Column(db.Integer, db.ForeignKey('departments.department_id'))
    appointments = db.relationship('Appointment', backref='doctor')

class Patient(db.Model):
    __tablename__ = 'patients'
    id = db.Column(db.Integer, primary_key=True, name='patient_id')
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False, name='patient_name')
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.String(10))
    contact_info = db.Column(db.String(100))
    address = db.Column(db.Text)
    medical_history = db.Column(db.Text)
    appointments = db.relationship('Appointment', backref='patient')

class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True, name='appointment_id')
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.patient_id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.doctor_id'), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(20), default='Booked')
    reason = db.Column(db.Text)
    notes = db.Column(db.Text)
    treatment = db.relationship('Treatment', backref='appointment', uselist=False)

    # This enforces the unique constraints from your design
    __table_args__ = (
        db.UniqueConstraint('doctor_id', 'appointment_date', 'appointment_time', name='uq_doctor_day_time'),
        db.UniqueConstraint('patient_id', 'appointment_date', 'appointment_time', name='uq_patient_day_time'),
    )

class Treatment(db.Model):
    __tablename__ = 'treatments'
    id = db.Column(db.Integer, primary_key=True, name='treatment_id')
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.appointment_id'), nullable=False)
    diagnosis = db.Column(db.Text)
    prescription = db.Column(db.Text)
    notes = db.Column(db.Text)
    treatment_date = db.Column(db.DateTime, default=datetime.now(datetime.timezone.utc))