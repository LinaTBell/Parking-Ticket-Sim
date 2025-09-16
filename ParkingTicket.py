import math

class ParkingTicket:
    def __init__(self, car: 'ParkedCar', officer: 'PoliceOfficer', illegal_minutes: int):
        self.car = car
        self.officer_name = officer.name
        self.badge_number = officer.badge_number
        self.illegal_minutes = illegal_minutes
        self.fine = self.calculate_fine()

    def calculate_fine(self) -> float:
        hours_over = math.ceil(self.illegal_minutes / 60)
        if hours_over <= 1:
            return 25.0
        return 25.0 + (hours_over - 1) * 10.0

    def __str__(self) -> str:
        return (f"Parking Ticket\n"
                f"Car: {self.car}\n"
                f"Officer: {self.officer_name}, Badge: {self.badge_number}\n"
                f"Illegal Minutes: {self.illegal_minutes}\n"
                f"Fine: ${self.fine:.2f}")