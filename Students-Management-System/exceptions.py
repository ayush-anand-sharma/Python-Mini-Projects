
# StudentNotFoundError: Custom exception used when a requested student does not exist.
class StudentNotFoundError(Exception):  # Creates a custom exception by inheriting from Python's built-in Exception class.
    """Raised when a student does not exist."""  # Describes the situation in which this exception is raised.
    pass  # Keeps the custom exception class empty because it only represents a specific type of error.


# DuplicateStudentError: Custom exception used when a student ID is already registered.
class DuplicateStudentError(Exception):  # Creates a custom exception for duplicate student records.
    """Raised when student ID already exists."""  # Describes the situation in which this exception is raised.
    pass  # Keeps the custom exception class empty because it only represents a specific type of error.


# InvalidStudentDataError: Custom exception used when student information is missing or invalid.
class InvalidStudentDataError(Exception):  # Creates a custom exception for invalid student information.
    """Raised when student information is invalid."""  # Describes the situation in which this exception is raised.
    pass  # Keeps the custom exception class empty because it only represents a specific type of error.
