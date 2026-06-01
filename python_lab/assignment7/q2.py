#hospital billing system
import random 
class haspatal:

    def billing_system(self):

        total_bill=0
        quantity_list=[]
        price_list=[]

        name = input("Enter the name of the patient : ")
        
        consultation_fees=int(input("Enter the consultation fees : "))
        surgical_fees=int(input("Enter the surgical fees : "))
        medicine_types=int(input("Enter the number of different medicines : "))
        for i in range (0,medicine_types):
         quantity_list.append(int(input("Enter the quantity of the medicine : ")))
         price_list.append(int(input("Enter the price of the medicine : ")))
        bill_id=random.randint(50, 100)

        for i in range(0,len(quantity_list)):
         total_bill=total_bill+quantity_list[i]*price_list[i]
        total_bill=total_bill+consultation_fees
        total_bill=total_bill+surgical_fees

        print(f"---------------\nBill Id : {bill_id}\nPatient Name : {name}\nTotal Bill : {total_bill}\n---------------")

bill=haspatal()
bill.billing_system()
