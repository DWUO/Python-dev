class PaymentMethod:
    """Base class for payment processors"""

    def pay(self, amount : float) -> str:
        if not isinstance(amount ,(int,float)) or isinstance(amount,bool):
            raise TypeError("Amount must be a number.")
        if amount <=0:
            raise ValueError("Amount mst be greater than zero !")
        return f"Processed {amount:,.2f}Rs via generic payment."

class CreditCard(PaymentMethod):
    """Overrides pay() to add a 2% card processing fee"""

    def pay(self , amount:float)-> str:
        # Validate via parent first, OR validate here; let's reuse parent's check !
        super().pay(amount)
        total = amount*1.02
        return f"Charged {total:,.2f}Rs to Credit Card (incl. 2% fee)."

class UPI(PaymentMethod):
    """Overrides pay() with zero extra fee."""

    def pay(self, amount:float)->str:
        super().pay(amount)
        return f"Paid {amount:,.2f}Rs instantly via UPI."

class CryptoWallet:
    """Unrelated class (does NOT inherit from PaymentMethod) - DUCK TYPING !"""

    def pay(self , amount : float)-> str:
        if not isinstance(amount , ( float , int)) or isinstance(amount , bool) or amount <= 0:
            raise ValueError("Amount must be positive number.")
        return f"Transferred {amount:,.2f}Rs equivalent in Crypto"


def checkout(processor,amount:float)->None:
    """Polymerphic function : works with ANY object that has .pay(amount)"""

    if not hasattr(processor , "pay"):
        raise TypeError("Processors must implement a .pay() method.")
    print(processor.pay(amount))


processors = [CreditCard(),UPI()]
for p in processors:
    checkout(p,1000)
# if __name__ == "__main__":
#     processors = [CreditCard() , UPI(), CryptoWallet()]
#     for p in processors:
#         checkout(p,1000)