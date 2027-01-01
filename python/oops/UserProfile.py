class UserProfile:

  def __init__(self , username : str , email : str , age : int) -> None:
    if not isinstance(username,str):
      raise TypeError("username must be a string.")
    if not username.strip():
      raise ValueError("username cannot be empty.")

    self._username : str = username.strip()
    self.email : str = email
    self.age : int = age

  @property
  def username(self)-> str:
    return self._username


  @property
  def email(self) -> str:
    return self._email

  @property
  def age(self) -> int:
    return self._age

  @email.setter
  def email(self,value : str):
    if not isinstance(value, str) :
      raise TypeError("email must be a string.")
    if  "@" not in value or  "." not in value or not value.strip():
      raise ValueError("Invalid email.")
    self._email = value.strip().lower()

  @age.setter
  def age(self,value : int):
    if isinstance (value,bool) or not isinstance(value,int):
      raise TypeError("age must be an integer.")
    if not (13 <= value <= 120):
      raise ValueError("invalid age sorry bro.")
    self._age = value


if __name__ =="__main__":
  user = UserProfile("dwuo" , "dwuo.codes@gmail.com" ,19 )
  print(user.username , user.email , user.age)
  user.email = "new@example.com"
  user.age = 21
  print("Updated:", user.email, user.age)

  try:
        user.username = "hacker"
  except AttributeError as err:
        print(f"Caught AttributeError: {err}")

  try:
        user.age = True
  except TypeError as err:
        print(f"Caught TypeError: {err}")

  try:
        user.email = "not-an-email"
  except ValueError as err:
        print(f"Caught ValueError: {err}")