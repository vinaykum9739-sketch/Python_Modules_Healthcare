# Healthcare Clinic Management System — Python Modules

## About This Project
This project is part of my **Healthcare Data Analytics** learning journey.
I built this while learning **Python Modules & Libraries**.

This is my **2nd Python project** — my first was on Error Handling.

---

## What I Built
A modular Python project to manage patient data, billing, and analytics for a healthcare clinic — using custom modules and Python built-in libraries.

---

## Project Structure

```
Python_Modules_Project/
│
├── clinic_utils.py       — Patient greeting, bill calculation, senior citizen check
├── hospital_utils.py     — Patient name, age, room number management
├── billing_utils.py      — Total bill and discount calculation
├── math_utils.py         — Square and cube functions
├── modules_practice.py   — Built-in modules with healthcare examples
├── main.py               — Main file that imports and runs all modules
└── README.md             — Project description
```

---

## Custom Modules Built

| Module | What it does |
|---|---|
| clinic_utils.py | Greet patient, calculate bill, check senior citizen eligibility |
| hospital_utils.py | Manage patient name, age, room number |
| billing_utils.py | Calculate total bill, apply discount percentage |
| math_utils.py | Calculate square and cube of numbers |

---

## Built-in Python Modules Used

| Module | Healthcare Use Case |
|---|---|
| math | Insurance claim rounding, hospital stay billing, medical loan calculation |
| statistics | Mean, median, std deviation on patient billing data |
| random | Patient ID generation, audit sample selection |

---

## 4 Ways to Import a Module — All Demonstrated

```python
# Way 1 — import module
import clinic_utils
clinic_utils.greet_patient("Ravi")

# Way 2 — from module import function
from billing_utils import total_bill, discount_bill
total_bill(800, 1200, 500)

# Way 3 — import module as alias
import hospital_utils as hu
hu.patient_name("Nayana")

# Way 4 — from module import *
from math_utils import *
square(5)
```

---

## Concepts Covered
- What is a module and why we use it
- Difference between a module and a library
- 4 different ways to import a module
- Creating your own custom module
- Using dir() to explore modules
- Real healthcare analyst use cases for math, statistics, and random

---

## How to Run
1. Clone or download this repository
2. Open terminal in the project folder
3. Run: `python main.py`
4. To see built-in module examples: `python modules_practice.py`

---

## Tools Used
- Python 3
- VS Code

---

## My Learning Path
Python → Pandas → SQL → Power BI → Statistics → Healthcare Data Analytics

---

*This project is part of my daily learning journey. I post updates on LinkedIn.*
