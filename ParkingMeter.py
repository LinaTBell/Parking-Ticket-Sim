class ParkingMeter:
  def __init__(self, minutes_purchased: int = 60):
      self._minutes_purchased = minutes_purchased

  @property
  def minutes_purchased(self) -> int:
      return self._minutes_purchased

  @minutes_purchased.setter
  def minutes_purchased(self, minutes: int):
      if minutes <= 0:
          raise ValueError("Minutes purchased must be positive")
      self._minutes_purchased = minutes