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

def main():
    # Scenario 1: Car is parked legally
    print("\nScenario 1: Car is parked legally")
    car1 = ParkedCar("Toyota", "Camry", "Red", "XYZ123", 30)
    meter1 = ParkingMeter(40)
    officer1 = PoliceOfficer("John Doe", "5678")
    run_inspection(car1, meter1, officer1)

    # Scenario 2: Car is parked illegally (less than an hour over)
    print("\nScenario 2: Car is parked illegally (less than an hour over)")
    car2 = ParkedCar("Honda", "Accord", "Blue", "ABC987", 70)
    meter2 = ParkingMeter(60)
    officer2 = PoliceOfficer("Jane Smith", "1234")
    run_inspection(car2, meter2, officer2)

    # Scenario 3: Car is parked illegally (multiple hours over)
    print("\nScenario 3: Car is parked illegally (multiple hours over)")
    car3 = ParkedCar("Ford", "Mustang", "Black", "LMN456", 190)
    meter3 = ParkingMeter(60)
    officer3 = PoliceOfficer("James Brown", "4321")
    run_inspection(car3, meter3, officer3)

    # Scenario 4: Multiple cars in a parking lot
    print("\nScenario 4: Multiple cars in a parking lot")
    officer4 = PoliceOfficer("Sarah Green", "9999")
    cars = [
        ParkedCar("Nissan", "Altima", "White", "JKL321", 60),
        ParkedCar("Chevy", "Malibu", "Silver", "QWE789", 80),
        ParkedCar("BMW", "X5", "Black", "BMW999", 500),
        ParkedCar("Mazda", "3", "Blue", "MAZ321", 45)
    ]
    meters = [
        ParkingMeter(60),
        ParkingMeter(60),
        ParkingMeter(60),
        ParkingMeter(60)
    ]

    for car, meter in zip(cars, meters):
        run_inspection(car, meter, officer4)

if __name__ == "__main__":
    main()