# LoanProcessingQA.py

import math


# Loan calculation function
def calculate_loan(
    age,
    salary,
    existing_loan,
    credit_score,
    employment_type,
    requested_amount,
    tenure
):

    # Input validation
    if age < 18 or age > 70:
        raise ValueError("Invalid age")

    if salary <= 0:
        raise ValueError("Invalid salary")

    if existing_loan < 0:
        raise ValueError("Invalid existing loan")

    if credit_score < 300 or credit_score > 900:
        raise ValueError("Invalid credit score")

    if requested_amount <= 0:
        raise ValueError("Invalid loan amount")

    if tenure <= 0:
        raise ValueError("Invalid tenure")

    # Debt-to-income ratio
    monthly_existing_loan = existing_loan / 60
    dti = (monthly_existing_loan / salary) * 100

    # Employment category
    employment_type = employment_type.lower()

    if employment_type == "salaried":
        factor = 1.0

    elif employment_type == "self-employed":
        factor = 0.9

    elif employment_type == "business":
        factor = 0.85

    else:
        factor = 0.8

    # Eligible loan amount
    eligible_amount = salary * 20 * factor

    # Interest rate based on credit score
    if credit_score >= 750:
        rate = 8.0

    elif credit_score >= 650:
        rate = 10.0

    elif credit_score >= 600:
        rate = 12.0

    else:
        rate = 15.0

    # Loan approval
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
    monthly_rate = rate / (12 * 100)
    months = tenure * 12

    emi = (
        requested_amount
        * monthly_rate
        * (1 + monthly_rate) ** months
        / ((1 + monthly_rate) ** months - 1)
    )

    return dti, eligible_amount, rate, emi, approved


# ==================================================
# QA TESTING
# ==================================================

passed = 0
failed = 0


def test(name, condition):
    global passed, failed

    if condition:
        print("[PASS]", name)
        passed += 1

    else:
        print("[FAIL]", name)
        failed += 1


print("========================================")
print(" BANKING LOAN APPROVAL - QA TESTING")
print("========================================")


# --------------------------------------------------
# TEST 1: Minimum Age
# --------------------------------------------------

try:

    calculate_loan(
        18,
        50000,
        0,
        750,
        "Salaried",
        500000,
        5
    )

    test("Minimum age = 18", True)

except ValueError:

    test("Minimum age = 18", False)


# --------------------------------------------------
# TEST 2: Maximum Age
# --------------------------------------------------

try:

    calculate_loan(
        70,
        50000,
        0,
        750,
        "Salaried",
        500000,
        5
    )

    test("Maximum age = 70", True)

except ValueError:

    test("Maximum age = 70", False)


# --------------------------------------------------
# TEST 3: Invalid Salary
# --------------------------------------------------

try:

    calculate_loan(
        30,
        -50000,
        0,
        750,
        "Salaried",
        500000,
        5
    )

    test("Invalid salary rejected", False)

except ValueError:

    test("Invalid salary rejected", True)


# --------------------------------------------------
# TEST 4: Poor Credit Score
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        50000,
        0,
        500,
        "Salaried",
        500000,
        5
    )

    test(
        "Poor credit score causes rejection",
        result[4] is False
    )

except Exception:

    test(
        "Poor credit score causes rejection",
        False
    )


# --------------------------------------------------
# TEST 5: Existing Loan Exceeding Threshold
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        50000,
        2000000,
        750,
        "Salaried",
        500000,
        5
    )

    test(
        "Existing loan exceeding threshold causes rejection",
        result[4] is False
    )

except Exception:

    test(
        "Existing loan exceeding threshold causes rejection",
        False
    )


# --------------------------------------------------
# TEST 6: High Debt-to-Income Ratio
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        20000,
        1500000,
        750,
        "Salaried",
        200000,
        5
    )

    test(
        "High debt-to-income ratio causes rejection",
        result[0] > 40 and result[4] is False
    )

except Exception:

    test(
        "High debt-to-income ratio causes rejection",
        False
    )


# --------------------------------------------------
# TEST 7: Salaried Employment
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        50000,
        0,
        750,
        "Salaried",
        500000,
        5
    )

    test(
        "Salaried employment category",
        result[1] == 1000000
    )

except Exception:

    test(
        "Salaried employment category",
        False
    )


# --------------------------------------------------
# TEST 8: Self-Employed Employment
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        50000,
        0,
        750,
        "Self-Employed",
        500000,
        5
    )

    # 50000 × 20 × 0.9 = 900000

    test(
        "Self-employed employment category",
        result[1] == 900000
    )

except Exception:

    test(
        "Self-employed employment category",
        False
    )


# --------------------------------------------------
# TEST 9: Business Employment
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        50000,
        0,
        750,
        "Business",
        500000,
        5
    )

    # 50000 × 20 × 0.85 = 850000

    test(
        "Business employment category",
        result[1] == 850000
    )

except Exception:

    test(
        "Business employment category",
        False
    )


# --------------------------------------------------
# TEST 10: Boundary Loan Amount
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        50000,
        0,
        750,
        "Salaried",
        1000000,
        5
    )

    test(
        "Boundary loan amount accepted",
        result[1] >= 1000000
    )

except Exception:

    test(
        "Boundary loan amount accepted",
        False
    )


# --------------------------------------------------
# TEST 11: EMI Calculation Accuracy
# --------------------------------------------------

try:

    result = calculate_loan(
        30,
        50000,
        0,
        750,
        "Salaried",
        500000,
        5
    )

    rate = 8 / (12 * 100)

    months = 60

    expected_emi = (
        500000
        * rate
        * (1 + rate) ** months
        / ((1 + rate) ** months - 1)
    )

    test(
        "EMI calculation accuracy",
        math.isclose(
            result[3],
            expected_emi,
            rel_tol=1e-6
        )
    )

except Exception:

    test(
        "EMI calculation accuracy",
        False
    )


# --------------------------------------------------
# TEST 12: Invalid Loan Amount
# --------------------------------------------------

try:

    calculate_loan(
        30,
        50000,
        0,
        750,
        "Salaried",
        -100,
        5
    )

    test(
        "Invalid loan amount handling",
        False
    )

except ValueError:

    test(
        "Invalid loan amount handling",
        True
    )


# --------------------------------------------------
# TEST 13: Exception Handling
# --------------------------------------------------

try:

    calculate_loan(
        30,
        "invalid",
        0,
        750,
        "Salaried",
        500000,
        5
    )

    test(
        "Exception handling",
        False
    )

except (ValueError, TypeError):

    test(
        "Exception handling",
        True
    )


# ==================================================
# FINAL RESULT
# ==================================================

print("\n========================================")
print(" QA TESTING COMPLETED")
print("Passed:", passed)
print("Failed:", failed)
print("========================================")


# Jenkins result
if failed > 0:

    raise SystemExit(1)

else:

    raise SystemExit(0)