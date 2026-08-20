from ParkingManagement import ParkingManagement

passed = 0
failed = 0


def test(no, name, inputs, expected, actual):
    global passed, failed

    result = "PASS" if expected == actual else "FAIL"

    print("\n" + "=" * 75)
    print("TEST CASE", no)
    print("=" * 75)
    print("Test Name       :", name)
    print("Input           :", inputs)
    print("Expected Result :", expected)
    print("Actual Result   :", actual)
    print("Test Result     :", result)

    if result == "PASS":
        passed += 1
    else:
        failed += 1


# 1 Full parking lot
try:
    p = ParkingManagement()
    for i, v in enumerate(["Bike", "Car", "Car", "SUV", "Truck", "Electric"]):
        p.enter("V" + str(i), v)

    p.enter("V7", "Car")
    test(1, "Full Parking Lot", "All slots occupied", "Error", "Accepted")
except ValueError:
    test(1, "Full Parking Lot", "All slots occupied", "Error", "Error")


# 2 Wrong vehicle-slot combination
try:
    p = ParkingManagement()
    result = p.compatible("Bike", "C1")

    test(2, "Wrong Vehicle-Slot Combination",
         "Bike in Car slot", False, result)
except:
    test(2, "Wrong Vehicle-Slot Combination",
         "Bike in Car slot", False, True)


# 3 Duplicate vehicle
try:
    p = ParkingManagement()
    p.enter("V100", "Car")
    p.enter("V100", "Car")

    test(3, "Duplicate Vehicle",
         "Same vehicle entered twice", "Error", "Accepted")
except ValueError:
    test(3, "Duplicate Vehicle",
         "Same vehicle entered twice", "Error", "Error")


# 4 Lost ticket
try:
    p = ParkingManagement()
    fee = p.exit("UNKNOWN", 2, lost=True)

    test(4, "Lost Ticket",
         "Lost ticket", 200, fee)
except:
    test(4, "Lost Ticket",
         "Lost ticket", 200, "Error")


# 5 Early exit
try:
    p = ParkingManagement()
    p.enter("V200", "Bike")
    fee = p.exit("V200", 0.5)

    test(5, "Early Exit",
         "Bike, 0.5 hour", 20, fee)
except:
    test(5, "Early Exit",
         "0.5 hour", 20, "Error")


# 6 Overnight parking
try:
    p = ParkingManagement()
    p.enter("V300", "Car")
    fee = p.exit("V300", 25)

    test(6, "Overnight Parking",
         "Car, 25 hours", 2000, fee)
except:
    test(6, "Overnight Parking",
         "Car, 25 hours", 2000, "Error")


# 7 Peak-hour pricing
try:
    p = ParkingManagement()
    p.enter("V400", "Car")
    fee = p.exit("V400", 2, peak=True)

    test(7, "Peak-Hour Pricing",
         "Car, 2 hours, Peak=True", 120, fee)
except:
    test(7, "Peak-Hour Pricing",
         "Peak=True", 120, "Error")


# 8 EV charging fee
try:
    p = ParkingManagement()
    p.enter("EV001", "Electric")
    fee = p.exit("EV001", 2, charging=True)

    test(8, "EV Charging Fee",
         "Electric vehicle, 2 hours, Charging=True", 150, fee)
except:
    test(8, "EV Charging Fee",
         "EV charging", 150, "Error")


print("\n" + "=" * 75)
print("                         FINAL QA RESULT")
print("=" * 75)
print("Total Test Cases :", passed + failed)
print("Passed           :", passed)
print("Failed           :", failed)

if failed == 0:
    print("Overall Result   : ALL TEST CASES PASSED")
else:
    print("Overall Result   : SOME TEST CASES FAILED")

print("=" * 75)

if failed > 0:
    raise SystemExit(1)