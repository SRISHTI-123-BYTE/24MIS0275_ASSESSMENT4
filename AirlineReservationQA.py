from AirlineReservation import AirlineReservation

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


# 1 Successful Booking
try:
    a = AirlineReservation()
    r = a.book("P1", "AI101", 50, "2026-08-20",
               "2026-09-20", "Adult", "Economy", 10)

    test(1, "Successful Booking",
         "Passenger=P1, Economy, Seats=50",
         True, "P1" in a.bookings)
except Exception as e:
    test(1, "Successful Booking",
         "Passenger=P1", True, False)


# 2 Double Booking
try:
    a = AirlineReservation()
    a.book("P2", "AI101", 50, "2026-08-20",
           "2026-09-20", "Adult", "Economy", 10)
    a.book("P2", "AI101", 50, "2026-08-20",
           "2026-09-20", "Adult", "Economy", 10)

    test(2, "Double Booking",
         "Same passenger booked twice",
         "Error", "Accepted")
except ValueError as e:
    test(2, "Double Booking",
         "Same passenger booked twice",
         "Error", "Error")


# 3 Cancellation
try:
    a = AirlineReservation()
    r = a.book("P3", "AI101", 50, "2026-08-20",
               "2026-09-20", "Adult", "Economy", 10)
    refund = a.cancel("P3")

    test(3, "Cancellation",
         "Passenger=P3",
         True, "P3" not in a.bookings)
except:
    test(3, "Cancellation",
         "Passenger=P3", True, False)


# 4 Refund
try:
    a = AirlineReservation()
    r = a.book("P4", "AI101", 50, "2026-08-20",
               "2026-09-20", "Adult", "Economy", 10)
    refund = a.cancel("P4")

    test(4, "Refund Calculation",
         "Cancellation refund = 80%",
         r["total"] * 0.80,
         refund)
except:
    test(4, "Refund Calculation",
         "80% refund", True, False)


# 5 Fully Booked Flight
try:
    a = AirlineReservation()
    a.book("P5", "AI101", 0, "2026-08-20",
           "2026-09-20", "Adult", "Economy", 10)

    test(5, "Fully Booked Flight",
         "Available Seats=0",
         "Error", "Accepted")
except ValueError:
    test(5, "Fully Booked Flight",
         "Available Seats=0",
         "Error", "Error")


# 6 Invalid Passenger
try:
    a = AirlineReservation()
    a.book("P6", "AI101", 50, "2026-08-20",
           "2026-09-20", "Invalid", "Economy", 10)

    test(6, "Invalid Passenger",
         "Passenger Type=Invalid",
         "Error", "Accepted")
except ValueError:
    test(6, "Invalid Passenger",
         "Passenger Type=Invalid",
         "Error", "Error")


# 7 Excess Baggage
try:
    a = AirlineReservation()
    r = a.book("P7", "AI101", 50, "2026-08-20",
               "2026-09-20", "Adult", "Economy", 20)

    test(7, "Excess Baggage",
         "Economy, Baggage=20kg, Free=15kg",
         500, r["baggage_charge"])
except:
    test(7, "Excess Baggage",
         "Baggage=20kg", 500, "Error")


# 8 Dynamic Fare Calculation
try:
    a = AirlineReservation()

    r1 = a.fare(
        50,
        "2026-08-20",
        "2026-09-20",
        "Adult",
        "Economy"
    )

    r2 = a.fare(
        10,
        "2026-08-20",
        "2026-08-22",
        "Adult",
        "Economy"
    )

    test(8, "Dynamic Fare Calculation",
         "Normal fare vs low seats + near travel date",
         True, r2 > r1)
except:
    test(8, "Dynamic Fare Calculation",
         "Dynamic pricing", True, False)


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