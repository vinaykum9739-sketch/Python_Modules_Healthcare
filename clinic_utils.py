# clinic_utils.py
# Module for managing patient information in a clinic

def greet_patient(name):
    # Greets the patient by name
    print("Welcome to the clinic,", name)

def calculate_bill(medicine, doctor_fee, lab_test):
    # Adds medicine, doctor fee and lab test costs
    total = medicine + doctor_fee + lab_test
    print("Total Bill: Rs.", total)

def is_senior_citizen(age):
    # Checks if the patient is a senior citizen
    # Senior citizen = age 60 or above
    if age >= 60:
        print(age, "years — Senior citizen. 10% discount applies.")
    else:
        print(age, "years — Not a senior citizen.")

def patient_details(name, age, room):
    # Prints all patient details in one line
    print("Welcome to the Clinic", name + ",", "Patient age is", age, "and Room number is", room)
