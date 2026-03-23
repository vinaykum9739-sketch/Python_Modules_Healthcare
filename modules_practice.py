# modules_practice.py
# Exploring Python built-in modules with healthcare examples

import math
import statistics as stats
import random

print("=" * 50)
print("MATH MODULE — Healthcare Examples")
print("=" * 50)

# 1. Rounding up insurance claim amount
claim_amount = 15750.30
rounded_claim = math.ceil(claim_amount)
print("Original claim   : Rs.", claim_amount)
print("Rounded up claim : Rs.", rounded_claim)

# 2. Calculating complete days of hospital stay
stay_days = 4.8
complete_days = math.floor(stay_days)
room_charge_per_day = 2500
total_room_charge = complete_days * room_charge_per_day
print("Complete days for billing :", complete_days)
print("Total room charge         : Rs.", total_room_charge)

# 3. Medical loan repayment calculation
principal = 100000
rate = 0.08
years = 3
amount = principal * math.pow(1 + rate, years)
print("Loan taken        : Rs.", principal)
print("Repayment (3 yrs) : Rs.", round(amount, 2))

# 4. Value of pi
print("Value of pi :", math.pi)


print()
print("=" * 50)
print("STATISTICS MODULE — Patient Billing Analysis")
print("=" * 50)

# Patient bills for the month
patient_bills = [12000, 45000, 8500, 32000, 19500,
                 27000, 15000, 62000, 9000, 41000]

print("Patient bills    :", patient_bills)
print("Average bill     : Rs.", stats.mean(patient_bills))
print("Median bill      : Rs.", stats.median(patient_bills))
print("Std deviation    : Rs.", round(stats.stdev(patient_bills), 2))
print("Insight: Mean is higher than median because high claims pull the average up.")
print("Median gives a better picture of the typical patient bill.")


print()
print("=" * 50)
print("RANDOM MODULE — Sampling and Test Data")
print("=" * 50)

# 1. Generate random patient ID
patient_id = random.randint(100000, 999999)
print("Generated Patient ID :", patient_id)

# 2. Randomly select claims for audit
claim_ids = ["C001", "C002", "C003", "C004", "C005",
             "C006", "C007", "C008", "C009", "C010"]
audit_sample = random.sample(claim_ids, 3)
print("Claims selected for audit :", audit_sample)

# 3. Generate mock bill for testing
mock_bill = random.uniform(5000, 75000)
print("Mock bill amount : Rs.", round(mock_bill, 2))
