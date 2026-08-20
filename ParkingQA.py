from ParkingManagement import ParkingManagement

passed = 0
failed = 0

def test(no, name, inp, expected, actual):
    global passed, failed
    result = "PASS" if expected == actual else "FAIL"

    print("\n" + "=" * 70)
    print("TEST CASE", no)
    print("=" * 70)
    print("Test Name       :", name)
    print("Input           :", inp)
    print("Expected Result :", expected)
    print("Actual Result   :", actual)
    print("Test Result     :", result)

    if result == "PASS":
        passed += 1
    else:
        failed += 1


print("=" * 70)
print("              SMART PARKING - QA TESTING")
print("=" * 70)

# 1 Full parking lot
p = ParkingManagement()
try:
    p.enter("B1", "Bike")
    p.enter("C1", "Car")
    p.enter("C2", "Car")
    p.enter("S1", "SUV")
    p.enter("T1", "Truck")
    p.enter("E1", "Electric")
    p.enter("C3", "Car")
    actual = "Accepted"
except ValueError:
    actual = "Error"

test(1, "Full Parking Lot", "All slots occupied", "Error", actual)


# 2 Wrong vehicle-slot
p = ParkingManagement()
actual = p.compatible("Bike", "C1")
test(2, "Wrong Vehicle-Slot Combination",
     "Bike in Car slot", False, actual)


# 3 Duplicate vehicle
p = ParkingManagement()
p.enter("CAR001", "Car")
try:
    p.enter("CAR001", "Car")
    actual = "Accepted"
except ValueError:
    actual = "Error"

test(3, "Duplicate Vehicle",
     "CAR001 entered twice", "Error", actual)


# 4 Lost ticket
p = ParkingManagement()
actual = p.exit("UNKNOWN", 2, lost=True)

test(4, "Lost Ticket",
     "Lost ticket", 200, actual)


# 5 Early exit
p = ParkingManagement()
p.enter("BIKE001", "Bike")
actual = p.exit("BIKE001", 0.5)

test(5, "Early Exit",
     "Bike for 0.5 hour", 20, actual)


# 6 Overnight parking
p = ParkingManagement()
p.enter("CAR002", "Car")
actual = p.exit("CAR002", 25)

test(6, "Overnight Parking",
     "Car for 25 hours", 2000, actual)


# 7 Peak-hour pricing
p = ParkingManagement()
p.enter("CAR003", "Car")
actual = p.exit("CAR003", 2, peak=True)

test(7, "Peak-Hour Pricing",
     "Car, 2 hours, Peak", 120, actual)


# 8 EV charging
p = ParkingManagement()
p.enter("EV001", "Electric")
actual = p.exit("EV001", 2, charging=True)

test(8, "EV Charging Fee",
     "EV, 2 hours, Charging", 150, actual)


print("\n" + "=" * 70)
print("                       FINAL QA RESULT")
print("=" * 70)
print("Total Test Cases :", passed + failed)
print("Passed           :", passed)
print("Failed           :", failed)

if failed == 0:
    print("Overall Result   : ALL TEST CASES PASSED")
else:
    print("Overall Result   : SOME TEST CASES FAILED")

print("=" * 70)