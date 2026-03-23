# main.py
# Healthcare Clinic Management System
# This file imports and uses all custom modules

print("=" * 50)
print("CLINIC UTILS — Way 1: import module")
print("=" * 50)
import clinic_utils
clinic_utils.greet_patient("Ravi")
clinic_utils.calculate_bill(500, 800, 300)
clinic_utils.is_senior_citizen(65)
clinic_utils.is_senior_citizen(34)
clinic_utils.patient_details("Nayana", 52, 12)


print()
print("=" * 50)
print("HOSPITAL UTILS — Way 3: import module as alias")
print("=" * 50)
import hospital_utils as hu
hu.patient_name("Nayana")
hu.patient_age(52)
hu.room_number(12)


print()
print("=" * 50)
print("BILLING UTILS — Way 2: from module import function")
print("=" * 50)
from billing_utils import total_bill, discount_bill
total_bill(800, 1200, 500)
discount_bill(3000, 20)


print()
print("=" * 50)
print("MATH UTILS — Way 4: from module import *")
print("=" * 50)
from math_utils import *
square(5)
cube(3)
