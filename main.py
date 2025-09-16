from ParkedCar import ParkedCar
from ParkingMeter import ParkingMeter
from PoliceOfficer import PoliceOfficer
    from ParkingTicket import ParkingTicket

    def run_inspection(car: ParkedCar, meter: ParkingMeter, officer: PoliceOfficer):
        ticket = officer.inspect_car(car, meter)
        if ticket:
            print(ticket)
        else:
            print(f"No ticket issued for {car} - Legally parked")

    def get_positive_integer(prompt: str) -> int:
        while True:
            try:
                value = int(input(prompt))
                if value <= 0:
                    raise ValueError("Value must be positive")
                return value
            except ValueError as e:
                print(f"Invalid input: {e}. Please try again.")

    def main():
        print("Parking Ticket System - Manual Data Entry")

        # Get officer information
        officer_name = input("Enter officer name: ")
        badge_number = input("Enter officer badge number: ")
        officer = PoliceOfficer(officer_name, badge_number)

        # Get number of cars to inspect
        num_cars = get_positive_integer("Enter the number of cars to inspect: ")

        cars = []
        meters = []

        # Collect data for each car and meter
        for i in range(num_cars):
            print(f"\nEntering details for Car {i + 1}")
            make = input("Enter car make: ")
            model = input("Enter car model: ")
            color = input("Enter car color: ")
            license_number = input("Enter license plate number: ")
            minutes_parked = get_positive_integer("Enter minutes parked: ")
            minutes_purchased = get_positive_integer("Enter minutes purchased on meter: ")

            car = ParkedCar(make, model, color, license_number, minutes_parked)
            meter = ParkingMeter(minutes_purchased)
            cars.append(car)
            meters.append(meter)

        # Run inspections
        print("\nInspection Results:")
        for car, meter in zip(cars, meters):
            print(f"\nInspecting {car}")
            run_inspection(car, meter, officer)

    if __name__ == "__main__":
        main()