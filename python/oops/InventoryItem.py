class InventoryItem:
  tax_rate = 0.18
  total_item: int = 0

  def __init__(self,name: str, price: float, stock: int = 0) -> None:
    if not isinstance(name , str):
      raise TypeError("name must be a string.")
    if not name.strip():
      raise ValueError("name  must be non empty  string." )

    if isinstance(price , bool) or not isinstance(price , (int,float)):
      raise TypeError("price must be a number.")
    if price < 0 :
      raise ValueError("price cannot be negative.")

    if isinstance(stock,bool) or not isinstance(stock,int):
      raise TypeError("stock must be a number.")
    if stock <= 0:
       raise ValueError("stock has to be greater than zero.")


    self.name : str = name.strip().lower()
    self.price : float = float(price)
    self.stock : int = stock
    InventoryItem.total_item +=1

  def restock(self,quantity : int ) -> int:
    if not isinstance(quantity,int) or isinstance(quantity,bool):
      raise TypeError("quantity must be a integer.")
    if quantity <=0:
      raise ValueError("quatity must be greater than 0.")

    self.stock += quantity
    return self.stock

  def sell(self,quantity : int)-> float:
    if not isinstance(quantity,int) or isinstance(quantity,bool):
      raise TypeError("quantity must be a integer.")
    if quantity <=0:
      raise ValueError("quatity must be greater than 0.")

    if quantity > self.stock:
      raise ValueError("insufficient stocks.")

    self.stock -= quantity
    return round(quantity * self.price * ( 1 + InventoryItem.tax_rate),2)

  def is_in_stock(self)->bool:
    if self.stock > 0:
      return True 
    else:
      return False


if __name__ =="__main__":
  item1 = InventoryItem("urx core 75 He" , 4299.00 , stock=2)
  item2 = InventoryItem("urx m1" , 2299.00 , 1)

  print(f"Total items : {InventoryItem.total_item}")
  print(f"Restocking item1 : {item1.restock(1)}")
  print(f"Selling item 2 : {item2.sell(1)}")
  print(f"Is item 2 in stock? : ",item2.is_in_stock())

  try:
    item3 = InventoryItem("urx m1 ultra" , 2299.00 , 1)
    print(f"lol {item3.sell(4)}")
  except (TypeError,ValueError) as err:
    print("Acha ji sojao")