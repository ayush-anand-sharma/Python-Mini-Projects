# Parent location: Mini-Hospital-Management/ (project root folder).
# File: hospital.py
# Purpose: Manages in-memory patient, doctor, and appointment records.

from models import Patient, Doctor, Appointment  # Imports the data classes managed by Hospital.
from exception import PatientNotFoundError, DoctorNotFoundError  # Imports lookup errors raised by searches.


class Hospital:  # Coordinates creating, finding, and connecting hospital records.
    def __init__(self):  # Initializes the in-memory collections used by this hospital.
        self.patient = []  # Holds all Patient objects.
        self.doctors = []  # Holds all Doctor objects.
        self.appointments = []  # Holds all Appointment objects.

    # -------------------------- ADD ---------------------------------------
    def add_patient(self, name, age, disease):  # Creates and stores a patient.
        patient = Patient(len(self.patient) + 1, name, age, disease)  # Assigns the next list-based ID and builds the patient.
        self.patient.append(patient)  # Adds the new patient to the hospital collection.
        return patient  # Returns the created patient to the caller.

    def add_doctor(self, name, age, specialization):  # Creates and stores a doctor.
        doctor = Doctor(len(self.doctors) + 1, name, age, specialization)  # Assigns the next list-based ID and builds the doctor.
        self.doctors.append(doctor)  # Adds the new doctor to the hospital collection.
        return doctor  # Returns the created doctor to the caller.

    # ------------------------- FIND ---------------------------------------
    def find_patient(self, patient_id):  # Looks up a patient by their identifier.
        for p in self.patient:  # Checks each stored patient; p is the current patient object.
            if p.id == patient_id:  # Compares the current patient's ID with the requested ID.
                return p  # Returns the matching patient object.
        raise PatientNotFoundError(f"Patient ID {patient_id} not found")  # Reports when no patient matched.

    def find_doctor(self, doctor_id):  # Looks up a doctor by their identifier.
        for d in self.doctors:  # Checks each stored doctor; d is the current doctor object.
            if d.id == doctor_id:  # Compares the current doctor's ID with the requested ID.
                return d  # Returns the matching doctor object.
        raise DoctorNotFoundError(f"Doctor ID {doctor_id} not found")  # Reports when no doctor matched.

    # ----------------------- APPOINTMENTS ---------------------------------
    def book_appointment(self, patient_id, doctor_id, date):  # Validates IDs and creates an appointment.
        self.find_patient(patient_id)  # Confirms the patient exists or raises its not-found error.
        self.find_doctor(doctor_id)  # Confirms the doctor exists or raises its not-found error.
        appt = Appointment(len(self.appointments) + 1, patient_id, doctor_id, date)  # Builds an appointment with the next ID.
        self.appointments.append(appt)  # Saves the appointment in the hospital collection.
        return appt  # Returns the created appointment.

    def get_appointment_details(self):  # Builds display strings for stored appointments.
        result = []  # Collects the formatted appointment descriptions.
        for a in self.appointments:  # Processes each appointment; a is the current appointment object.
            patient = self.find_patient(a.patient_id)  # Finds the patient linked by this appointment.
            doctor = self.find_doctor(a.doctor_id)  # Finds the doctor linked by this appointment.
            result.append(f"[{a.id}] {patient.name} Dr. {doctor.name} on {a.date}")  # Adds a readable appointment summary.
            return result  # Returns summaries collected so far; with current indentation this happens after the first appointment.