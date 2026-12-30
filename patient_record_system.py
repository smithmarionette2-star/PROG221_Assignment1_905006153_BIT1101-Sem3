# Patient Record System
# Object-Oriented Programming Assignment (PROJ211)
# Domain: Health
# Uses only fictional data — no real personal information is stored.

class Patient:
    # Class variable to keep track of how many patients have been created
    total_patients = 0

    def __init__(self, name, patient_id, age, condition="None"):
        self.name = name
        self.patient_id = patient_id
        self.age = age
        self.condition = condition
        Patient.total_patients += 1

    # Instance method
    def display_info(self):
        print(f"Patient ID   : {self.patient_id}")
        print(f"Name         : {self.name}")
        print(f"Age          : {self.age}")
        print(f"Condition    : {self.condition}")
        print("-" * 30)

    # Instance method
    def update_record(self, new_condition):
        old = self.condition
        self.condition = new_condition
        print(f"Record updated for {self.name}: {old} → {self.condition}")

    # Class method
    @classmethod
    def get_total_patients(cls):
        return cls.total_patients

    # Class method (alternative way to create a patient)
    @classmethod
    def create_patient(cls, name, patient_id, age, condition="None"):
        return cls(name, patient_id, age, condition)

    # Static method
    @staticmethod
    def is_valid_age(age):
        return 0 < age < 120


class Doctor:
    def __init__(self, name, doctor_id, specialty):
        self.name = name
        self.doctor_id = doctor_id
        self.specialty = specialty

    # Instance method
    def display_info(self):
        print(f"Doctor ID    : {self.doctor_id}")
        print(f"Name         : {self.name}")
        print(f"Specialty    : {self.specialty}")
        print("-" * 30)

    # Method that interacts with a Patient object
    def treat_patient(self, patient, new_condition):
        print(f"\nDr. {self.name} is treating patient {patient.name}...")
        patient.update_record(new_condition)

# ---------- Data Structure: Dictionary ----------
# Stores Patient objects using patient_id as the key
patients = {}


def add_patient(patient):
    """Add a patient to the dictionary if the ID is not already used."""
    if patient.patient_id in patients:
        print(f"Error: Patient ID {patient.patient_id} already exists.")
        return
    patients[patient.patient_id] = patient
    print(f"Patient '{patient.name}' added successfully.")


def display_all_patients():
    """Loop through the dictionary and display every patient."""
    if not patients:
        print("No patients in the system yet.")
        return

    print("\n========== ALL PATIENT RECORDS ==========")
    for patient in patients.values():
        patient.display_info()


# ---------- Example Usage / Demonstration ----------
if __name__ == "__main__":
    print("=== Patient Record System (Demo) ===\n")

    # Create patients using both normal constructor and class method
    p1 = Patient.create_patient("Aminata Kamara", "P001", 28, "Malaria")
    p2 = Patient("Mohamed Sesay", "P002", 45, "Hypertension")
    p3 = Patient("Fatmata Conteh", "P003", 19, "Fever")

    # Validate age with static method before adding
    if Patient.is_valid_age(p1.age):
        add_patient(p1)
    add_patient(p2)
    add_patient(p3)

    # Create a doctor
    doctor = Doctor("Dr. Amina Jalloh", "D001", "General Practitioner")
    doctor.display_info()

    # Interaction between objects
    doctor.treat_patient(p1, "Recovered")
    doctor.treat_patient(p3, "Under Observation")

    # Display everything
    display_all_patients()

    # Show class method result
    print(f"Total patients registered: {Patient.get_total_patients()}")