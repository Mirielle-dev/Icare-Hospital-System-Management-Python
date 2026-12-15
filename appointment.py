import csv

class Appointment:
    def __init__(self, appointment_id, appointment_date, patient_id, doctor_id, status ):
        self.appointment_id = appointment_id
        self.appointment_date = appointment_date
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.status= status


    #1 Display appointments details
    def display_info(self):
        print (f" Appointment: {self.appointment_id}  | Date: {self.appointment_date} | "
            f"PatientID : {self.patient_id}  | DoctorID : {self.doctor_id} ")

     #2  Reschedule to a new date
    def reschedule(self, new_date):
        self.appointment_date = new_date
        self.status = "Scheduled"
        print(f"Appointment {self.appointment_id} moved to {new_date}. ")

    #3 Cancel the appointment
    def cancel(self):
        self.status = "Cancelled"
        print(f"Appointment {self.appointment_id} has been cancelled. ")

    #4 return appointment data as a dictionary
    def save_to_dict(self):
      return {
          "patient_id": self.patient_id,
          "name": self.name,
          "specialization": self.specialization,
          "patient_count": len (self.patients)
     }


a1= Appointment("A01", "2026-11-10", "P01", "D01", "Scheduled" )
a2= Appointment("A02", "2026-10-31", "P02", "D01", "Scheduled" )


a1.reschedule('2026-12-15')


#creating a csv file for data management
appointments= [
    ['appointment_id', 'apppointment_date', 'patient_id', 'doctor_id', 'status'],
    ['A01', '12-12-2026', "P01", 'D05','Scheduled'],
    ['A02', '05-12-2026', "P02", 'D05', 'Scheduled'],
    ['A03', '30-11-2026', "P03", 'D03', 'Cancelled'],
    ['A04', '28-11-2026',"P04" , 'D03', 'Cancelled'],
    ['A05', '25-11-2026',"P05" , 'D01', 'Cancelled']
    ]

with open("appointments.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)

    for a in appointments:
         writer.writerow(a)

# saving tha appointments together after scheduling them
  def save_appointment(appointment):
      with open("appointments.csv", "a", newline ="") as file:
          writer= csv.writer(file)
          writer.writerow(Appointment)

          print("Appointment saved successfully")