# billing system
total_amount=float(input("Enter the total amount of purchase : "))

if (total_amount>=30000):
       final_amount=(total_amount*95)/100
print(f"discount : {total_amount-final_amount}")
print(f"your total amount {total_amount}-{total_amount-final_amount} : {final_amount}")
