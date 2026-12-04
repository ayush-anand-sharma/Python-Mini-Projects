# Parent location: Mini-Hospital-Management/ (project root folder).
# File: models.py
# Purpose: Defines the data classes for people, patients, doctors, and appointments.

from exception import InvalidInputError  # Imports the project error used for invalid person data.


class Person:  # Base class that holds fields shared by patients and doctors.
    """Base class inherited by Patient and Doctor."""  # Summarizes the shared model role.

    def __init__(self, person_id, name, age):  # Initializes and validates common person data.
        if not name.strip():  # Checks that the supplied name contains non-whitespace text.
            raise InvalidInputError("No name is there")  # Stops creation when the name is blank.
        if age <= 0 or age > 120:  # Checks that age falls within the accepted range.
            raise InvalidInputError("Age will be Between 1 to 120")  # Reports an out-of-range age.
        self.id = person_id  # Stores the unique person identifier.
        self.name = name  # Stores the person's name.
        self.age = age  # Stores the person's age.


class Patient(Person):  # Extends Person with patient-specific information.
    def __init__(self, person_id, name, age, disease):  # Creates a patient with shared and disease data.
        super().__init__(person_id, name, age)  # Runs the base validation and stores common fields.
        self.disease = disease  # Stores the patient's disease description.

    def __str__(self):  # Provides a readable patient representation for display.
        return f"[{self.id}] {self.name} | Age: {self.age} | Disease: {self.disease}"  # Formats patient details.


class Doctor(Person):  # Extends Person with doctor-specific information.
    def __init__(self, person_id, name, age, specilization):  # Creates a doctor with their specialization.
        super().__init__(person_id, name, age)  # Runs the base validation and stores common fields.
        self.specilization = specilization  # Stores the doctor's specialization.

    def __str__(self):  # Provides a readable doctor representation for display.
        return f"[{self.id}] Dr. {self.name} | Age: {self.age} | {self.specilization}"  # Formats doctor details.


class Appointment:  # Stores the links and date for one patient-doctor appointment.
    def __init__(self, appt_id, patient_id, doctor_id, date):  # Initializes an appointment record.
        self.id = appt_id  # Stores the unique appointment identifier.
        self.patient_id = patient_id  # Stores the ID of the patient attending.
        self.doctor_id = doctor_id  # Stores the ID of the doctor attending.
        self.date = date  # Stores the appointment date text.
    