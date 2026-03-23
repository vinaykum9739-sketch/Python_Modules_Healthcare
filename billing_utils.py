# billing_utils.py
# Module for calculating patient bills and applying discounts

def total_bill(medicine, doctor_fee, lab_fee):
    # Adds all 3 costs and prints the total
    total = medicine + doctor_fee + lab_fee
    print("Total bill of the patient is Rs.", total)

def discount_bill(total, discount_percentage):
    # Calculates discounted amount
    # Formula: discounted = total - (total x discount% / 100)
    discount_amount = total * discount_percentage / 100
    discounted_amount = total - discount_amount
    print("After discount of", discount_percentage, "%, the total bill is Rs.", discounted_amount)
