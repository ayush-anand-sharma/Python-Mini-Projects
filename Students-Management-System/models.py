
# Import custom exceptions from the exceptions.py file.
from exceptions import (  # These exceptions are used to handle student-related errors.
    StudentNotFoundError,  # Raised when a student ID does not exist.
    DuplicateStudentError,  # Raised when a student ID already exists.
    InvalidStudentDataError  # Raised when student information is invalid.
)  # End of exception imports.


# Student class: Represents an individual student and stores their information.
class Student:  # Defines the Student class.

    # Constructor: Initializes a student object with the given details.
    def __init__(self, student_id, name, age, course):  # Runs automatically when a Student object is created.
        self.student_id = student_id  # Stores the unique ID of the student.
        self.name = name  # Stores the student's name.
        self.age = age  # Stores the student's age.
        self.course = course  # Stores the student's course.

    # Display function: Prints all the details of a student in a formatted manner.
    def display(self):  # Defines the method used to display student information.
        print("-" * 35)  # Prints a separator line.
        print(f"Student ID : {self.student_id}")  # Displays the student's ID.
        print(f"Name       : {self.name}")  # Displays the student's name.
        print(f"Age        : {self.age}")  # Displays the student's age.
        print(f"Course     : {self.course}")  # Displays the student's course.
        print("-" * 35)  # Prints another separator line.


# StudentManagement class: Handles all student records and provides CRUD operations.
# CRUD stands for Create, Read, Update, and Delete.
class StudentManagement:  # Defines the StudentManagement class.

    # Constructor: Initializes an empty dictionary to store student records.
    def __init__(self):  # Runs automatically when a StudentManagement object is created.
        self.students = {}  # Creates an empty dictionary to store student objects using their IDs as keys.

    # Add Student function: Validates student details and adds a new student record.
    def add_student(self, student_id, name, age, course):  # Defines the method for adding a student.

        # Validation: Check whether any required field is empty.
        if not student_id or not name or not course:  # Checks whether ID, name, or course is missing.
            raise InvalidStudentDataError(  # Raises a custom exception for invalid student information.
                "All fields are required!"  # Specifies the error message.
            )  # Ends the exception statement.

        # Duplicate Check: Prevents adding a student with an existing ID.
        if student_id in self.students:  # Checks whether the student ID already exists in the dictionary.
            raise DuplicateStudentError(  # Raises an exception if the ID is already registered.
                "Student ID already exists!"  # Specifies the duplicate ID error message.
            )  # Ends the exception statement.

        # Age Validation: Ensures that the student's age is greater than zero.
        if age <= 0:  # Checks whether the entered age is zero or negative.
            raise InvalidStudentDataError(  # Raises an exception for an invalid age.
                "Age must be greater than zero!"  # Specifies the age validation error message.
            )  # Ends the exception statement.

        # Create and Store Student: Create a Student object and save it in the dictionary.
        student = Student(student_id, name, age, course)  # Creates a new Student object using the supplied details.
        self.students[student_id] = student  # Stores the student object using the student ID as the dictionary key.

        print("\nStudent added successfully!")  # Displays a success message after adding the student.

    # View Students function: Displays all student records stored in the dictionary.
    def view_students(self):  # Defines the method for viewing all students.

        # Check whether the dictionary is empty before displaying records.
        if not self.students:  # Checks whether there are no student records available.
            print("\nNo students found!")  # Displays a message if no students exist.
            return  # Exits the function because there are no records to display.

        print("\n===== STUDENT RECORDS =====")  # Displays the heading for student records.

        # Loop through all stored student objects and display their details.
        for student in self.students.values():  # Iterates through all Student objects in the dictionary.
            student.display()  # Calls the display method of the current student object.

    # Search Student function: Finds a student using their unique student ID.
    def search_student(self, student_id):  # Defines the method for searching a student.

        # Check whether the entered student ID exists in the dictionary.
        if student_id not in self.students:  # Checks whether the requested student ID is missing.
            raise StudentNotFoundError(  # Raises a custom exception if the student does not exist.
                "Student not found!"  # Specifies the error message.
            )  # Ends the exception statement.

        # Display the details of the student whose ID matches the entered ID.
        self.students[student_id].display()  # Retrieves the student object and calls its display method.

    # Update Student function: Modifies the details of an existing student.
    def update_student(self, student_id, name, age, course):  # Defines the method for updating student details.

        # Check whether the student exists before updating the record.
        if student_id not in self.students:  # Checks whether the entered student ID is missing.
            raise StudentNotFoundError(  # Raises an exception if the student does not exist.
                "Student not found!"  # Specifies the error message.
            )  # Ends the exception statement.

        # Validate the updated name and course to ensure neither is empty.
        if not name or not course:  # Checks whether the new name or course is missing.
            raise InvalidStudentDataError(  # Raises an exception for missing updated information.
                "Name and course cannot be empty!"  # Specifies the validation error message.
            )  # Ends the exception statement.

        # Validate the updated age to ensure it is greater than zero.
        if age <= 0:  # Checks whether the new age is zero or negative.
            raise InvalidStudentDataError(  # Raises an exception for an invalid age.
                "Age must be greater than zero!"  # Specifies the age validation error message.
            )  # Ends the exception statement.

        # Retrieve the existing student object from the dictionary.
        student = self.students[student_id]  # Stores the matching student object in the student variable.

        # Update the existing student's attributes with the new information.
        student.name = name  # Updates the student's name.
        student.age = age  # Updates the student's age.
        student.course = course  # Updates the student's course.

        print("\nStudent updated successfully!")  # Displays a success message after updating the record.

    # Delete Student function: Removes an existing student record using the student ID.
    def delete_student(self, student_id):  # Defines the method for deleting a student.

        # Check whether the student exists before attempting deletion.
        if student_id not in self.students:  # Checks whether the entered student ID is missing.
            raise StudentNotFoundError(  # Raises an exception if the student does not exist.
                "Student not found!"  # Specifies the error message.
            )  # Ends the exception statement.

        # Delete the student record from the dictionary using its ID.
        del self.students[student_id]  # Removes the student object associated with the given ID.

        print("\nStudent deleted successfully!")  # Displays a success message after deleting the student.
