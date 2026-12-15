import csv

#declaration of the bill class
class Bill:
    def __init__(self, bill_id, patient_id, amount, status):
        self.bill_id = bill_id
        self.patient_id = patient_id
        self.amount = amount
        self.status = status


    #1 Display bills details
    def display_info(self):
         print (f" Bill: {self.bill_id}  | Amount: €{self.amount:.2f} | "
                f"PatientID : {self.patient_id}  | Status : {self.status} ")


    #2 Mark the bill as paid
    def mark_paid(self):
         self.status = "Paid"
         print(f"Bill {self.bill_id}  (€{self.amount:.2f}) has been paid. ")


    #3 Discount on bill(for people in people or insurance)
    def discount_applied(self, discount_percent):
         if 0 <= discount_percent <= 100:
             discount= self.amount * (discount_percent / 100)
             self.amount -= discount
             print(f"Applied {discount_percent}% discount. The new amount to pay is €{self.amount:.2f} ")
         else:
             print("No discount")


    #4 return bills data as a dictionary
    def save_to_dict(self):
         return {
             "bill_id": self.bill_id,
             "patient_id": self.patient_id,
             "amount": self.amount,
             "status": self.status
         }


b1= Bill("B01", "P01", 150.00, "Paid" )
b2= Bill("B02", "P02", 300.00, "Pending")

b2.discount_applied(10)


#creating a csv file for data management
bills= [
    ['bill_id','bill_date', 'patient_id', 'amount($)', 'status'],
    ['B01','12-12-2026', 'P01',150.00 , 'Paid'],
    ['B02','05-12-2026', 'P02', 200.00, 'Pending'],
    ['B03','03-12-2026', 'P03', 250.20, 'Paid'],
    ['B04','30-11-2026', 'P04', 223.00, 'Pending'],
    ['B05','28-11-2026', 'P05', 86.00, 'Paid']
    ]

with open("bills.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)

    for b in bills:
         writer.writerow(b)


#update a bill to mark it as paid or pending
def update_bill_status(bill_id, new_status):

    rows = []
    found = False

    with open("bills.csv", "r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
             if row[0] == bill_id:
                row[3] = new_status
                found = True

             rows.append(row)

    if found:
         with open("bills.csv", "w", newline="") as file:
              writer = csv.writer(file)
              writer.writerows(rows)

    return found