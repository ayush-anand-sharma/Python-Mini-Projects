# Parent location: Mini-Hospital-Management/ (project root folder).
# File: main.py
# Purpose: Displays the terminal menu, accepts user input, and calls Hospital operations.

from hospital import Hospital  # Imports the application logic and its in-memory record collections.
from exception import HospitalError  # Imports the base error caught and displayed by this interface.


def show_menu():  # Displays the available actions to the user.
    print("\n=====HOSPITAL MANAGEMENT SYSTEM======")  # Prints the menu heading.
    print("1. Add Patient")  # Shows the patient-creation option.
    print("2. Add Doctor")  # Shows the doctor-creation option.
    print("3. View Patient")  # Shows the patient-list option.
    print("4. View Doctors")  # Shows the doctor-list option.
    print("5. Book Appointment")  # Shows the appointment-creation option.
    print("6. Show Appointment")  # Shows the appointment-list option.
    print("7. Exit")  # Shows the option to leave the program.


def get_number(message):  # Reads an integer and repeats if the user enters non-numeric text.
    """Request a number again when the input is invalid."""  # Documents the input validation behavior.
    while True:  # Repeats until a valid integer is entered.
        try:  # Starts handling conversion errors from input.
            return int(input(message))  # Reads the prompt and returns its integer value.
        except ValueError:  # Handles text that cannot be converted to an integer.
            print("please Enter Number Only")  # Tells the user to enter numeric input.


def main():  # Runs the main menu loop and routes user choices.
    hospital = Hospital()  # Creates the application object that stores records.
    while True:  # Keeps the application open until the user chooses Exit.
        show_menu()  # Displays the choices before each user interaction.
        choice = input("Choice: ").strip()  # Reads the selected option and removes surrounding whitespace.
        try:  # Catches hospital-specific errors so the menu can continue.
            if choice == "1":  # Handles the add-patient menu option.
                name = input("Name: ")  # Reads the patient's name.
                age = get_number("Age: ")  # Reads and validates the patient's age as an integer.
                disease = input("Disease: ")  # Reads the patient's disease description.
                hospital.add_patient(name, age, disease)  # Creates and stores the patient.
                print("Patient add Successfully")  # Confirms the patient was added.
            elif choice == "2":  # Handles the add-doctor menu option.
                name = input("Name: ")  # Reads the doctor's name.
                age = get_number("Age: ")  # Reads and validates the doctor's age as an integer.
                spec = input("Specilization: ")  # Reads the doctor's specialization.
                hospital.add_doctor(name, age, spec)  # Creates and stores the doctor.
                print("Doctor add successfully")  # Confirms the doctor was added.
            elif choice == "3":  # Handles the list-patients menu option.
                if not hospital.patient:  # Checks whether the patient collection is empty.
                    print("No patient is found")  # Informs the user that there are no patients.
                for p in hospital.patient:  # Iterates through the stored patients; p is the current patient.
                    print(p)  # Prints the patient's readable string representation.
            elif choice == "4":  # Handles the list-doctors menu option.
                if not hospital.doctors:  # Checks whether the doctor collection is empty.
                    print("Nodoctor is found")  # Informs the user that there are no doctors.
                for d in hospital.doctors:  # Iterates through the stored doctors; d is the current doctor.
                    print(d)  # Prints the doctor's readable string representation.
            elif choice == "5":  # Handles the appointment-booking menu option.
                pid = get_number("Patient_ID: ")  # Reads the patient ID as an integer.
                did = get_number("Doctor_ID: ")  # Reads the doctor ID as an integer.
                date = input("Date(DD-MM-YYYY): ")  # Reads the appointment date.
                hospital.book_appointment(pid, did, date)  # Validates both IDs and stores the appointment.
                print("Appointment Add Successfully")  # Confirms the appointment was added.
            elif choice == "6":  # Handles the show-appointments menu option.
                details = hospital.get_appointment_details()  # Gets formatted summaries of appointments.
                if not details:  # Checks whether the returned summary list is empty.
                    print("No Appointment Found")  # Informs the user there are no appointments.
                for line in details:  # Iterates through appointment summaries; line is the current summary.
                    print(line)  # Prints the current appointment summary.
            elif choice == "7":  # Handles the exit menu option.
                print("Thank you! Bye")  # Displays a farewell message.
                break  # Leaves the menu loop and ends the application.
            else:  # Handles input that does not match a menu option.
                print("Wrong Choice Select Between 1-7")  # Asks the user to choose a valid option.
        except HospitalError as e:  # Handles known hospital errors; e contains the specific error details.
            print("Error: ", e)  # Displays the error without terminating the menu loop.


if __name__ == "__main__":  # Checks whether this file was run directly rather than imported.
    main()  # Starts the interactive program when run as the main script.