# LoanProcessingSystem.py

def loan_processing():
    try:
        print("===== BANKING LOAN APPROVAL SYSTEM =====")

        customer_id = input("Enter Customer ID: ")
        age = int(input("Enter Age: "))
        salary = float(input("Enter Monthly Salary: "))
        existing_loan = float(input("Enter Existing Loan Amount: "))
        credit_score = int(input("Enter Credit Score: "))
        employment_type = input("Enter Employment Type (Salaried/Self-Employed/Business): ")
        requested_amount = float(input("Enter Requested Loan Amount: "))
        tenure = int(input("Enter Loan Tenure (years): "))

        # Input validation
        if age < 18 or age > 70:
            raise ValueError("Invalid age. Age must be between 18 and 70.")

        if salary <= 0:
            raise ValueError("Salary must be greater than 0.")

        if existing_loan < 0:
            raise ValueError("Existing loan amount cannot be negative.")

        if credit_score < 300 or credit_score > 900:
            raise ValueError("Credit score must be between 300 and 900.")

        if requested_amount <= 0:
            raise ValueError("Requested loan amount must be greater than 0.")

        if tenure <= 0:
            raise ValueError("Loan tenure must be greater than 0.")

        # Debt-to-income ratio
        monthly_existing_loan = existing_loan / 60
        dti = ((monthly_existing_loan / salary) * 100)

        # Employment factor
        employment_type = employment_type.lower()

        if employment_type == "salaried":
            employment_factor = 1.0
        elif employment_type == "self-employed":
            employment_factor = 0.9
        elif employment_type == "business":
            employment_factor = 0.85
        else:
            employment_factor = 0.8

        # Eligible loan amount
        eligible_amount = salary * 20 * employment_factor

        # Credit score based interest rate
        if credit_score >= 750:
            interest_rate = 8.0
        elif credit_score >= 650:
            interest_rate = 10.0
        elif credit_score >= 600:
            interest_rate = 12.0
        else:
            interest_rate = 15.0

        # Approval conditions
        approved = True

        if age < 21 or age > 60:
            approved = False

        if credit_score < 600:
            approved = False

        if existing_loan > salary * 20:
            approved = False

        if dti > 40:
            approved = False

        if requested_amount > eligible_amount:
            approved = False

        # EMI calculation
        monthly_rate = interest_rate / (12 * 100)
        months = tenure * 12

        if monthly_rate == 0:
            emi = requested_amount / months
        else:
            emi = (
                requested_amount
                * monthly_rate
                * (1 + monthly_rate) ** months
                / ((1 + monthly_rate) ** months - 1)
            )

        # Output
        print("\n===== LOAN DETAILS =====")
        print("Customer ID:", customer_id)
        print("Debt-to-Income Ratio: {:.2f}%".format(dti))
        print("Eligible Loan Amount: {:.2f}".format(eligible_amount))
        print("Interest Rate: {:.2f}%".format(interest_rate))
        print("EMI: {:.2f}".format(emi))

        if approved:
            print("Loan Status: APPROVED")
        else:
            print("Loan Status: REJECTED")

    except ValueError as e:
        print("Input Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)


if __name__ == "__main__":
    loan_processing()