# Parent location: Mini-Hospital-Management/ (project root folder).
# File: exception.py
# Purpose: Defines custom errors used by the hospital application.

class HospitalError(Exception):  # Shared parent type for errors the app handles.
    """Base class for hospital-specific errors."""  # Describes the common error type.
    pass  # Leaves the base class behavior unchanged from Exception.


class PatientNotFoundError(HospitalError):  # Signals that a requested patient ID is missing.
    pass  # Uses HospitalError behavior without adding custom logic.


class DoctorNotFoundError(HospitalError):  # Signals that a requested doctor ID is missing.
    pass  # Uses HospitalError behavior without adding custom logic.


class InvalidInputError(HospitalError):  # Signals invalid user or model input.
    pass  # Uses HospitalError behavior without adding custom logic.