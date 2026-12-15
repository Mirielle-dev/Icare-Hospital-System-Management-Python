import csv

class Patient:
    def __init__(self, patient_id, name, age, diagnosis):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.diagnosis = diagnosis


    # 1 Display patient details
    def display_info(self):
        print(f" ID: {self.patient_id} | Name: {self.name} | Age: {self.age}")

     #Admitting a patient
    def admit(self):
         self.is_admitted = True
         return f"{self.name} has been admitted"

    # 2 Update the diagnosis
    def update_diagnosis(self, new_diagnosis):
        self.diagnosis = new_diagnosis

    # 3 Check if the patient is minor
    def is_minor(self):
     return self.age < 18

    # 4 return patients data as a dictionary
    def save_to_dict(self):
      return {
        "patient_id": self.patient_id,
        "name": self.name,
        "age": self.age,
        "diagnosis": self.diagnosis
     }

p1= Patient("P01", "Ines Agnes", 25, "cough")


#creating a csv file for data management
patients= [
    ['patient_id', 'name', 'age', 'diagnosis'],
    ['P01', 'Clara Bennett', 24, 'Flu'],
    ['P02', 'Marcus Vance', 18, 'Cough'],
    ['P03', 'Andre Peter', 30, 'Chest pain'],
    ['P04', 'Parker Ann', 22, 'Chest pain'],
    ['P05', 'Van Lord', 16, 'Headache']
    ]

with open("patients.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)

    for p in patients:
         writer.writerow(p)


p1.display_info()

p1.admit()

p1.update_diagnosis("Chest pain")

p1.save_to_dict()


#saving patients' details together
def save_patient(patient):
    with open("patients.csv", "a", newline ="") as file:
        writer= csv.writer(file)
        writer.writerow(patient)

        print("Patient saved successfully")