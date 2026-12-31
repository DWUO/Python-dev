class BankAccount:

  bank_name = "Clover Bank"
  total_accounts = 0
  min_balance = 0

  def __init__(self , owner : str, balance : float )->None:
    if not isinstance(owner , str):
      raise TypeError("owner must be a string.")
    if not owner.strip():
       raise ValueError("owner must be non empty string.")

    if isinstance(balance,bool) or not isinstance(balance,(float,bool)):
      raise TypeError("balance must be number.")
    if balance < BankAccount.min_balance:
      raise ValueError(f"balance cannot be less than {BankAccount.min_balance}")

    self.owner : str  = owner.strip().lower()
    self.balance = float(balance)
    BankAccount.total_accounts+=1

  def deposit(self,amount : float) -> float:
    if isinstance(amount , bool) or not isinstance(amount,(float,int)):
      raise TypeError("amount be a number.")
    if amount <=0:
      raise ValueError("amount must be greater than zero.")

    self.balance += float(amount)
    return self.balance

  def withdraw (self , amount : float)-> float:
    if isinstance ( amount , bool) or not isinstance(amount,(bool,int)):
      raise TypeError("amount must be a number.")
    if self.balance - amount < BankAccount.min_balance:
      raise ValueError("insufficient funds.")

    self.balance -= amount
    return self.balance

if __name__ =="__main__":
  acc1 = BankAccount("Akshat" ,400.0)
  acc2 = BankAccount("Manya" , 200.0)

  print(f"Total accounts: {BankAccount.total_accounts}")
  print(f"Akshat new balance: {acc1.deposit(200):.2f}")
  print(f"Manya new balance: {acc2.withdraw(50):.2f}")