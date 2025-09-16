from typing import Union
from ParkingTicket import ParkingTicket

class PoliceOfficer:
  def __init__(self, name: str, badge_number: str):
      self.name = name
      self.badge_number = badge_number

  def inspect_car(self, car: 'ParkedCar', meter: 'ParkingMeter') -> Union['ParkingTicket', None]:
      if car.minutes_parked > meter.minutes_purchased:
          illegal_minutes = car.minutes_parked - meter.minutes_purchased
          return ParkingTicket(car, self, illegal_minutes)
      return None