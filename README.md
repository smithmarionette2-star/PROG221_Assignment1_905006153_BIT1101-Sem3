# Patient Record System

A Python OOP project for the health domain (PROG211). It uses fictional data only.

## Features
- `Patient` and `Doctor` classes that interact
- Patient records stored in a dictionary, keyed by patient ID
- Instance, class and static methods

## How to run
Requires Python 3.

    python patient_record_system.py

## Alignment with DPG standards
- **Open source:** public code under the MIT Licence.
- **Inclusive and accessible:** clear text output, no paid software, runs offline.
- **Privacy-respecting:** fictional data, held in memory only.
- **Modular and reusable:** separate classes and functions that can be imported.

## Example usage
Input (from the code):

```python
p2 = Patient("Mohamed Sesay", "P002", 45, "Hypertension")
add_patient(p2)
```

Output of the full demo:

```
=== Patient Record System (Demo) ===

Patient 'Aminata Kamara' added successfully.
Patient 'Mohamed Sesay' added successfully.
Patient 'Fatmata Conteh' added successfully.
Doctor ID    : D001
Name         : Dr. Amina Jalloh
Specialty    : General Practitioner
------------------------------

Dr. Dr. Amina Jalloh is treating patient Aminata Kamara...
Record updated for Aminata Kamara: Malaria → Recovered

Dr. Dr. Amina Jalloh is treating patient Fatmata Conteh...
Record updated for Fatmata Conteh: Fever → Under Observation

========== ALL PATIENT RECORDS ==========
Patient ID   : P001
Name         : Aminata Kamara
Age          : 28
Condition    : Recovered
------------------------------
Patient ID   : P002
Name         : Mohamed Sesay
Age          : 45
Condition    : Hypertension
------------------------------
Patient ID   : P003
Name         : Fatmata Conteh
Age          : 19
Condition    : Under Observation
------------------------------
Total patients registered: 3
```
##Execution Screenshots
<img width="1366" height="720" alt="Screenshot 2026-12-30 114304" src="https://github.com/user-attachments/assets/b522c5da-a645-4aeb-b678-85561dbc1255" />

<img width="1366" height="768" alt="Screenshot 2026-12-30 105020" src="https://github.com/user-attachments/assets/7026f093-cc9e-4e58-85ff-5d10a13b27d4" />

