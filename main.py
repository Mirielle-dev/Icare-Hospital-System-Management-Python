#Importing classes and functions
from patients import Patient, save_patient
from staff import Doctor, save_doctor
from appointment import Appointment, save_appointment
from Bills import Bill, update_bill_status
import csv


#Function to read and display records from CSV files
def view_records(filename, title):

    print(f"\n ***  {title} ***")
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print("|".join(row))


def main():

#lists for temporary storage of data
    patients = []
    doctors = []
    appointments = []
    bills = []


#Loop in the main options of the system
    while True:
        print("\n --- Icare Hospital Management ---")
        print("1. Add patient")
        print("2. Add doctor")
        print("3. Schedule appointment")
        print("4. Create bill")
        print("5. Mark bill status")
        print("6. View all records")
        print("7. Exit")

        choice = input("\n Enter your choice (1-7): ")


        # Register a patient
        if choice == "1":

             patient_id = (input("Enter patient id: "))
             name = (input("Enter patient's name: "))
             try:
                age = int(input("Enter patient's age: "))
                if age <= 0 or age > 120:
                    print("Invalid age, please enter a value between 0 and 120")
                    continue
             except ValueError:
                 print("Invalid input! Please enter a valid numerical value between 0 and 120")
                 continue
             diagnosis = (input("Enter patient's diagnosis:"))
             patients.append(Patient(patient_id, name, age, diagnosis))
             save_patient([patient_id,name,age,diagnosis])
             print( f"Patient {name} has been registered")



        # Add a doctor
        elif choice == "2":
            doctor_id = (input("Enter doctor's id: "))
            name = (input("Enter doctor's name: "))
            specialization = (input("Enter specialization: "))
            doctors.append(Doctor(doctor_id, name, specialization))
            save_doctor([doctor_id, name, specialization])
            print( f"Doctor {name}, {specialization} has been added successfully")


        #Schedule an appointment
        elif choice == "3":
            appointment_id = (input("Enter appointment id: "))
            appointment_date = (input("Date and time DD-MM-YYYY HH:MM: "))
            patient_id = (input("Enter patient id: "))
            doctor_id = (input("Enter doctor's id: "))
            status = (input("(Scheduled/ Cancelled):"))
            appointments.append(Appointment(appointment_id, appointment_date, patient_id, doctor_id,status))
            save_appointment([appointment_id, appointment_date, patient_id, doctor_id,status])
            print(f"Appointment {appointment_id} of patient "
                  f"{patient_id} with doctor {doctor_id} has been scheduled")

       #create a bill
        elif choice == "4":
            bill_id = (input("Enter the id of the bill: "))
            bill_date = (input("Date & time DD-MM--YYYY HH:MM :"))
            patient_id = (input("Enter patient_id: "))
            amount= float (input("Enter the amount of the bill $: "))
            status = (input("Enter (Scheduled/ Cancelled): "))
            bills.append(Bill(bill_id, bill_date,patient_id, amount, status))
            print(f"Bill {bill_id} from patient {patient_id}, amount=$ {amount} has been created")

        #marking a bill
        elif choice == "5":
            bill_id = (input("Enter bill's id: "))
            print("1. Paid")
            print("2.Pending")

            status_choice = input("Choose bill status: ")
            if status_choice == "1":
                new_status = "Paid"

            elif status_choice == "2":
                new_status = "Pending"

            else:
                print("Invalid choice")

                continue

            found = update_bill_status (bill_id, new_status)
            if found:
                print(f"Bill {bill_id} has been updated successfully")
            else:
                print("Bill not found")


        #view all records
        elif choice == "6":

            view_records("patients.csv", "Patients")

            view_records("doctors.csv", "Doctors")

            view_records("appointments.csv", "Appointments")

            view_records("bills.csv", "Bills")

        elif choice == "7":
            print(" Thank you for visiting Icare Hospital Management")
            break

        else:
            print("Please enter a valid choice(number 1- number 7")




if __name__ == "__main__":
    main()