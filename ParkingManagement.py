class ParkingManagement:

    def __init__(self):
        self.slots = {
            "B1": "Bike",
            "C1": "Car",
            "C2": "Car",
            "S1": "SUV",
            "T1": "Truck",
            "E1": "Electric"
        }

        self.rates = {
            "Bike": 20,
            "Car": 40,
            "SUV": 60,
            "Truck": 80,
            "Electric": 50
        }

        self.occupied = {}

    def enter(self, vehicle_no, vehicle_type, vip=False):

        if vehicle_no in self.occupied:
            raise ValueError("Duplicate vehicle")

        if vehicle_type not in self.rates:
            raise ValueError("Invalid vehicle type")

        for slot, slot_type in self.slots.items():
            occupied_slots = [x["slot"] for x in self.occupied.values()]

            if slot not in occupied_slots and slot_type == vehicle_type:
                self.occupied[vehicle_no] = {
                    "slot": slot,
                    "type": vehicle_type,
                    "vip": vip
                }
                return slot

        raise ValueError("Parking lot full")

    def compatible(self, vehicle_type, slot):
        return self.slots.get(slot) == vehicle_type

    def exit(self, vehicle_no, hours, peak=False, charging=False, lost=False):

        if lost:
            return 200

        if vehicle_no not in self.occupied:
            raise ValueError("Invalid ticket")

        if hours < 0:
            raise ValueError("Invalid hours")

        data = self.occupied.pop(vehicle_no)

        if hours < 1:
            fee = 20
        else:
            fee = self.rates[data["type"]] * hours

        if hours > 24:
            fee *= 2

        if peak:
            fee *= 1.5

        if data["vip"]:
            fee *= 0.8

        if charging and data["type"] == "Electric":
            fee += 50

        return round(fee, 2)


if __name__ == "__main__":

    p = ParkingManagement()

    print("=" * 65)
    print("             SMART PARKING MANAGEMENT SYSTEM")
    print("=" * 65)

    slot = p.enter("TN01AB1234", "Car")

    print("\nVEHICLE ENTRY")
    print("-" * 65)
    print("Vehicle Number :", "TN01AB1234")
    print("Vehicle Type   :", "Car")
    print("Allocated Slot :", slot)

    fee = p.exit("TN01AB1234", 3)

    print("\nVEHICLE EXIT")
    print("-" * 65)
    print("Parking Hours  :", 3)
    print("Parking Fee    :", fee)

    slot = p.enter("TN02EV1234", "Electric")

    print("\nEV ENTRY")
    print("-" * 65)
    print("Vehicle Number :", "TN02EV1234")
    print("Vehicle Type   :", "Electric")
    print("Allocated Slot :", slot)

    fee = p.exit("TN02EV1234", 2, charging=True)

    print("EV Charging Fee Included")
    print("Total Fee      :", fee)

    print("\nSTATUS         : COMPLETED")
    print("=" * 65)