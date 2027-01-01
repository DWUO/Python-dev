class Temperature:

  def __init__(self , celsius : float)-> None:
    self._validate_celsius(celsius)
    self.celsius : float = float(celsius)


  @staticmethod
  def _validate_celsius(celsius: float):
    if isinstance(celsius,bool) or not isinstance(celsius,(int , float)):
      raise TypeError("celsius must be a number") 
    if celsius < -273.15:
      raise ValueError("absolute zero !!")  

  @classmethod
  def from_fahrenheit(cls , f: float)->"Temperature":
    if isinstance(f,bool) or not isinstance(f,(float,int)):
      raise TypeError("temp must be a number.")
    celsius = ( f - 32) * 5/9
    return cls(celsius)


  def __str__(self) -> str:
    return f"{self.celsius:.1f}°C"

  def __repr__(self) -> str:
    return f"Temperature(celsius={self.celsius!r})"

  def __eq__(self, other: object) -> bool:
    if not isinstance(other, Temperature):
        return NotImplemented
    return round(self.celsius, 2) == round(other.celsius, 2)

if __name__ =="__main__":
  t1 = Temperature(100)
  t2 = Temperature.from_fahrenheit(212)
  print(str(t1))
  print(str(t2))
  print(t1==t2)

  try:
    Temperature(-300)
  except ValueError as err:
    print(f"ValueError: {err}")

  try:
    Temperature(True)
  except TypeError as err:
    print(f"TypeError: {err}")