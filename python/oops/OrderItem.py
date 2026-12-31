class Orderitem:
  """Represents a single line item in a customer's shopping order."""

  def __init__(self, product_name:str, unit_price:float , quantity:int=1)->None:
    if not isinstance(product_name,str):
      raise TypeError("product_name must be a string.")
    if not product_name.strip():
      raise ValueError("product_nam cannot be empty.")


    if isinstance(unit_price,bool) or not isinstance(unit_price,(float,int)):
       raise TypeError("unit_price must be a number.")
    if  unit_price<=0:
      raise ValueError("Unit price must be greater than 0.")

    if isinstance(quantity,bool) or not isinstance(quantity,(float,int)):
      raise TypeError("quantity must be an integer.")

    if quantity <1:
      raise TypeError("quantity must be at least 1.")

    self.product_name:str = product_name.strip().lower()
    self.unit_price:float= float(unit_price)
    self.quantity:int= quantity


if __name__ == "__main__":
  laptop = Orderitem("Machenical Keyboard" , 7.99 , quantity=2)
  mouse = Orderitem("Urx core M1" , 30.21 , quantity=1)


  print(f"{laptop.product_name} x{laptop.quantity} = ${laptop.unit_price:.2f}")
  print(f"{mouse.product_name} x{mouse.quantity} = ${mouse.unit_price:.2f}")