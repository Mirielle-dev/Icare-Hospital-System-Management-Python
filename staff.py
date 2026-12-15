import csv

class Doctor:
    def __init__(self, doctor_id, name, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.patients = []

    #1 Display doctors details
    def display_info(self):
     print (f" ID: {self.doctor_id} | Dr: {self.name} | Specialization : {self.specialization}")

    #2 Assign a patient to a doctor
    def assign_patients(self, patient):
     self.patients.append (patient)
     print (f"Patient {patient.name} assigned to Dr. {self.name}")

    #3 List assigned patients
    def list_patients(self):
     if not self.patients:
         print (f"Dr. {self.name} currently has no assigned patients")
     else:
         print (f"Patients under Dr. {self.name}")
         for p in self.patients:
             print(f" - {p.name} (Diagnosis: {p.diagnosis})")

    #4 return doctors data as a dictionary
    def save_to_dict(self):
     return {
         "patient_id": self.patient_id,
         "name": self.name,
         "specialization": self.specialization,
         "patient_count": len (self.patients)
     }

d1= Doctor("D01", "Sofia Rossi", "Otolaryngologist" )
d2= Doctor("D02", "Nora Diallo",  "Generalist")



#creating a csv file for data management
doctors= [
    ['doctor_id', 'name', 'specialization'],
    ['D01', 'Sofia Rossi', 'Generalist'],
    ['D02', 'Nora Diallo', 'Generalist'],
    ['D03', 'Mateo Laurent', 'Cardiologist'],
    ['D04', 'Desmond Smith', 'Dermatologist'],
    ['D05', 'Kira Sollis', 'Otolaryngologist']
]

with open ("doctors.csv", "w", newline= "") as csvfile:
    writer = csv.writer(csvfile)

    for d in doctors:
        writer.writerow(d)


#saving doctors details together
def save_doctor(doctor):
    with open("doctors.csv", "a", newline ="") as file:
        writer = csv.writer(file)
        writer.writerow(doctor)

        print("Doctor added successfully")