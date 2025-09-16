class ParkedCar:
  def __init__(self, make: str, model: str, color: str, license_number: str, minutes_parked: int = 60):
      self.make = make
      self.model = model
      self.color = color
      self.license_number = license_number
      self._minutes_parked = minutes_parked

  @property
  def minutes_parked(self) -> int:
      return self._minutes_parked

  @minutes_parked.setter
  def minutes_parked(self, minutes: int):
      if minutes <= 0:
          raise ValueError("Minutes parked must be positive")
      self._minutes_parked = minutes

  def __str__(self) -> str:
      return f"{self.color} {self.make} {self.model}, License: {self.license_number}, Parked for {self._minutes_parked} minutes"