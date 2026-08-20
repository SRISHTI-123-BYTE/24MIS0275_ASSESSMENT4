def calculate_bill(patient, doctor, department, appointment_type, duration,
                   lab_tests, medicines, insurance, follow_up=False):

    fees = {
        "general": 500,
        "cardiology": 1000,
        "neurology": 1200,
        "orthopedic": 800,
        "pediatrics": 600
    }

    lab_prices = {
        "blood": 300,
        "urine": 200,
        "xray": 500,
        "mri": 3000,
        "ct": 2000
    }

    medicine_prices = {
        "paracetamol": 50,
        "antibiotic": 150,
        "vitamin": 100,
        "painkiller": 80
    }

    if not patient:
        raise ValueError("Invalid patient details")

    if not doctor:
        raise ValueError("Doctor is required")

    if department.lower() not in fees:
        raise ValueError("Invalid department")

    if duration <= 0:
        raise ValueError("Invalid consultation duration")

    consultation_fee = fees[department.lower()]

    if appointment_type.lower() == "emergency":
        consultation_fee *= 1.50
    elif appointment_type.lower() == "follow-up" or follow_up:
        consultation_fee *= 0.70

    if patient["age"] >= 60:
        consultation_fee *= 0.80

    lab_charges = 0

    for test in lab_tests:
        if test.lower() not in lab_prices:
            raise ValueError("Invalid lab test")
        lab_charges += lab_prices[test.lower()]

    medicine_charges = 0

    for medicine, quantity in medicines.items():
        if medicine.lower() not in medicine_prices:
            raise ValueError("Invalid medicine")
        if quantity <= 0:
            raise ValueError("Invalid medicine quantity")
        medicine_charges += medicine_prices[medicine.lower()] * quantity

    total = consultation_fee + lab_charges + medicine_charges

    if insurance:
        insurance_coverage = total * 0.80
    else:
        insurance_coverage = 0

    patient_payable = total - insurance_coverage

    return {
        "consultation_fee": consultation_fee,
        "lab_charges": lab_charges,
        "medicine_charges": medicine_charges,
        "insurance_coverage": insurance_coverage,
        "patient_payable": patient_payable
    }


if __name__ == "__main__":

    patient = {
        "id": "P101",
        "name": "Rahul",
        "age": 35
    }

    doctor = "Dr. Sharma"
    department = "Cardiology"
    appointment_type = "Regular"
    duration = 30

    lab_tests = ["blood", "xray"]

    medicines = {
        "paracetamol": 2,
        "vitamin": 1
    }

    insurance = True
    follow_up = False

    result = calculate_bill(
        patient,
        doctor,
        department,
        appointment_type,
        duration,
        lab_tests,
        medicines,
        insurance,
        follow_up
    )

    print("\n" + "=" * 60)
    print("       HOSPITAL APPOINTMENT AND BILLING SYSTEM")
    print("=" * 60)

    print("\nPATIENT DETAILS")
    print("-" * 60)
    print("Patient ID       :", patient["id"])
    print("Patient Name     :", patient["name"])
    print("Age              :", patient["age"])
    print("Doctor           :", doctor)
    print("Department       :", department)
    print("Appointment Type :", appointment_type)
    print("Duration         :", duration, "minutes")
    print("Insurance        :", "Yes" if insurance else "No")

    print("\nBILL DETAILS")
    print("-" * 60)
    print("Consultation Fee :", round(result["consultation_fee"], 2))
    print("Lab Charges      :", round(result["lab_charges"], 2))
    print("Medicine Charges :", round(result["medicine_charges"], 2))
    print("Insurance Cover  :", round(result["insurance_coverage"], 2))
    print("Patient Payable  :", round(result["patient_payable"], 2))

    print("-" * 60)
    print("BILL STATUS      : GENERATED SUCCESSFULLY")
    print("=" * 60)