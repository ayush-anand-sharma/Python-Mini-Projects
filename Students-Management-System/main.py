
# Import the StudentManagement class from the models.py file.
from models import StudentManagement  # Used to manage student records.

# Import custom exceptions from the exceptions.py file.
from exceptions import (  # These exceptions handle specific errors in the program.
    StudentNotFoundError,  # Raised when a student ID does not exist.
    DuplicateStudentError,  # Raised when a student ID already exists.
    InvalidStudentDataError  # Raised when student information is invalid.
)  # End of exception imports.


# Main function: Controls the entire Student Management System.
def main():  # Defines the main function of the program.

    # Create an object of StudentManagement to access its methods.
    system = StudentManagement()  # Initializes the student management system.

    # Display the menu repeatedly until the user chooses to exit.
    while True:  # Starts an infinite loop for continuous menu display.

        # Display the heading of the application.
        print("\n")  # Prints a blank line.
        print("=" * 40)  # Prints a decorative separator.
        print("       STUDENT MANAGEMENT SYSTEM")  # Displays the application title.
        print("=" * 40)  # Prints another separator.

        # Display all available operations to the user.
        print("1. Add Student")  # Option 1: Add a new student.
        print("2. View All Students")  # Option 2: Display all students.
        print("3. Search Student")  # Option 3: Search for a student.
        print("4. Update Student")  # Option 4: Update student information.
        print("5. Delete Student")  # Option 5: Delete a student record.
        print("6. Exit")  # Option 6: Exit the application.

        print("=" * 40)  # Prints a separator below the menu options.

        # Accept the user's menu selection.
        choice = input("Enter your choice: ")  # Stores the selected menu option.

        # Try block: Executes the selected operation and handles possible errors.
        try:  # Starts exception handling.

            # Option 1: Add a new student to the system.
            if choice == "1":  # Checks whether the user selected Add Student.

                # Collect the new student's information.
                student_id = input("Enter Student ID: ")  # Accepts the student's unique ID.
                name = input("Enter Student Name: ")  # Accepts the student's name.
                age = int(input("Enter Student Age: "))  # Accepts age and converts it into an integer.
                course = input("Enter Course: ")  # Accepts the student's course.

                # Call the add_student method to save the student.
                system.add_student(  # Calls the method responsible for adding students.
                    student_id, name, age, course  # Passes all student details as arguments.
                )  # Ends the method call.

            # Option 2: Display all student records.
            elif choice == "2":  # Checks whether the user selected View All Students.

                system.view_students()  # Calls the method that displays all stored students.

            # Option 3: Search for a student using their ID.
            elif choice == "3":  # Checks whether the user selected Search Student.

                student_id = input("Enter Student ID: ")  # Accepts the ID of the student to search.
                system.search_student(student_id)  # Searches and displays the matching student.

            # Option 4: Update the information of an existing student.
            elif choice == "4":  # Checks whether the user selected Update Student.

                # Collect the student ID and updated information.
                student_id = input("Enter Student ID: ")  # Accepts the ID of the student to update.
                name = input("Enter New Name: ")  # Accepts the updated student name.
                age = int(input("Enter New Age: "))  # Accepts the updated age as an integer.
                course = input("Enter New Course: ")  # Accepts the updated course.

                # Call the update_student method to modify the record.
                system.update_student(  # Calls the method responsible for updating student details.
                    student_id, name, age, course  # Passes the ID and updated student information.
                )  # Ends the method call.

            # Option 5: Delete an existing student record.
            elif choice == "5":  # Checks whether the user selected Delete Student.

                student_id = input("Enter Student ID: ")  # Accepts the ID of the student to delete.
                system.delete_student(student_id)  # Calls the method that deletes the student record.

            # Option 6: Exit the application.
            elif choice == "6":  # Checks whether the user selected Exit.

                print("\nThank you for using the system!")  # Displays a goodbye message.
                break  # Terminates the while loop and exits the menu.

            # Handle any menu selection that is not between 1 and 6.
            else:  # Executes when the user enters an invalid menu option.

                print("\nInvalid choice! Please try again.")  # Displays an invalid-choice message.

        # Handle errors caused by invalid integer input, such as entering letters for age.
        except ValueError:  # Catches ValueError exceptions.

            print("\nError: Please enter a valid number for age!")  # Displays an age input error.

        # Handle custom exceptions raised by the StudentManagement class.
        except (  # Starts a grouped exception handler.
            StudentNotFoundError,  # Handles cases where the requested student does not exist.
            DuplicateStudentError,  # Handles duplicate student ID errors.
            InvalidStudentDataError  # Handles invalid or missing student information.
        ) as e:  # Stores the caught exception in variable e.

            print(f"\nError: {e}")  # Displays the specific error message.

        # Handle any unexpected errors that were not handled above.
        except Exception as e:  # Catches other general exceptions.

            print(f"\nUnexpected Error: {e}")  # Displays the unexpected error message.


# Entry point: Ensures main() runs only when this file is executed directly.
if __name__ == "__main__":  # Checks whether this file is being run directly.
    main()  # Calls the main function to start the application.
