class BankAccount:
    bank_name:str="PyBank"
    min_balance:float=500.0
    total_accounts:int = 0

    def __init__(self,owner: str , balance: float)->None:
        if not isinstance(owner,str)  :
            raise TypeError("Owner name must be a string")
        if not owner.strip():
            raise ValueError("Owner name must be non-empty")
        if not isinstance(balance,(int ,float)) or isinstance (balance,bool)  :
            raise TypeError("Balance must be a number")
        if (balance < BankAccount.min_balance):
            raise ValueError(f"Balance must be atleast {BankAccount.min_balance}")

        self.owner:str = owner.strip().title()
        self.balance:float = float(balance)

        BankAccount.total_accounts+=1
                

    def summary(self)->str:
        return f"[{self.bank_name}] {self.owner}: {self.balance:,.2f} Rs"


if __name__ == "__main__":
    owner1 = BankAccount(" akshat" , 2000.00)
    owner2 = BankAccount("manya",1000.00)


    print(owner1.summary())
    print(owner2.summary())


    print(f"Total account: {BankAccount.total_accounts}")