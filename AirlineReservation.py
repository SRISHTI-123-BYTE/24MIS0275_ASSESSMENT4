from datetime import datetime


class AirlineReservation:

    def __init__(self):
        self.bookings = {}
        self.fares = {
            "Economy": 5000,
            "Business": 10000,
            "First": 18000
        }
        self.free_baggage = {
            "Economy": 15,
            "Business": 25,
            "First": 35
        }

    def fare(self, available_seats, booking_date, travel_date,
             passenger_type, seat_class):

        if seat_class not in self.fares:
            raise ValueError("Invalid class")

        days = (datetime.strptime(travel_date, "%Y-%m-%d") -
                datetime.strptime(booking_date, "%Y-%m-%d")).days

        if days < 0:
            raise ValueError("Invalid travel date")

        amount = self.fares[seat_class]

        if available_seats < 20:
            amount *= 1.20

        if days <= 3:
            amount *= 1.30
        elif days <= 7:
            amount *= 1.15

        if passenger_type.lower() == "senior":
            amount *= 0.85
        elif passenger_type.lower() == "child":
            amount *= 0.90
        elif passenger_type.lower() != "adult":
            raise ValueError("Invalid passenger")

        return round(amount, 2)

    def search(self, source, destination):
        if not source or not destination:
            raise ValueError("Invalid flight search")
        return f"{source} to {destination} available"

    def book(self, passenger, flight, available_seats,
             booking_date, travel_date, passenger_type,
             seat_class, baggage):

        if not passenger:
            raise ValueError("Invalid passenger")

        if available_seats <= 0:
            raise ValueError("Flight fully booked")

        if passenger in self.bookings:
            raise ValueError("Double booking")

        if baggage < 0:
            raise ValueError("Invalid baggage")

        amount = self.fare(
            available_seats,
            booking_date,
            travel_date,
            passenger_type,
            seat_class
        )

        free = self.free_baggage[seat_class]
        baggage_charge = max(0, baggage - free) * 100

        total = amount + baggage_charge

        self.bookings[passenger] = {
            "flight": flight,
            "fare": amount,
            "baggage": baggage_charge,
            "total": total
        }

        return {
            "fare": amount,
            "baggage_charge": baggage_charge,
            "total": total
        }

    def cancel(self, passenger):
        if passenger not in self.bookings:
            raise ValueError("Booking not found")

        total = self.bookings[passenger]["total"]
        refund = total * 0.80

        del self.bookings[passenger]

        return round(refund, 2)


if __name__ == "__main__":

    airline = AirlineReservation()

    print("\n" + "=" * 65)
    print("             AIRLINE RESERVATION SYSTEM")
    print("=" * 65)

    print("\nFLIGHT SEARCH")
    print("-" * 65)
    print(airline.search("Chennai", "Delhi"))

    print("\nBOOKING DETAILS")
    print("-" * 65)

    result = airline.book(
        "P101",
        "AI101",
        50,
        "2026-08-20",
        "2026-09-20",
        "Adult",
        "Economy",
        20
    )

    print("Passenger       : P101")
    print("Flight          : AI101")
    print("Class           : Economy")
    print("Fare            :", result["fare"])
    print("Baggage Charge  :", result["baggage_charge"])
    print("Total Amount    :", result["total"])

    print("\nCANCELLATION")
    print("-" * 65)

    refund = airline.cancel("P101")

    print("Refund Amount   :", refund)

    print("\nSTATUS          : COMPLETED")
    print("=" * 65)