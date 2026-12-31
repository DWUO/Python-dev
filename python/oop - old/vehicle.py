class Vehicle:
    def __init__(self , brand: str , model : str , mileage :float = 0.0 )->None:
        if not isinstance(brand,str) or not brand.strip():
            raise ValueError("Brand must be a non-empty  string")
        if not isinstance(model,str) or not model.strip():
            raise ValueError("Model must be a non-empty string")
        if not isinstance(mileage,(int , float)) or isinstance(mileage,bool) or mileage < 0:
            raise TypeError("Mileage must be a positive number")

        self.brand : str = brand.strip().title()
        self.model : str = model.strip().title()
        self.mileage : float = float(mileage)

    def drive(self , km : float) -> float:
        if not isinstance(km , (int,float)) or isinstance(km,bool) or km <= 0:
            raise TypeError("Km should be positive number")

        self.mileage += float(km)
        return self.mileage


class ElectricCar(Vehicle):
    def __init__(self, brand: str, model: str, battery_pct: int = 100 ,mileage:float = 0):
        super().__init__(brand, model, mileage)

        if not isinstance(battery_pct,int ) or isinstance(battery_pct,bool):
            raise TypeError("Battery percentage must be a number")

        if battery_pct > 100 or battery_pct < 0:
            raise ValueError("Battery percentage only lies between 0 - 100 ")

        self.battery_pct:int= battery_pct
    def charge(self,amount:int)-> int:
        if not isinstance(amount,(int)) or isinstance(amount, bool) or amount<=0:
            raise ValueError("Amount must be a positive number")

        if (self.battery_pct + amount) > 100:
            self.battery_pct = 100
        else:
            self.battery_pct += amount
        return self.battery_pct


if __name__ == "__main__":
    electric1 = ElectricCar("  tesla" , "Model 3" , battery_pct=60)
    electric2 = ElectricCar("McMurtry" , "Spéirling " , battery_pct=90)

    electric1.drive(120)
    electric1.charge(10)
    electric2.drive(220)
    electric2.charge(15)

    print(f"{electric1.brand} {electric1.model} have mileage of {electric1.mileage} and Battery percentage : {electric1.battery_pct}%")
    print(f"{electric2.brand} {electric2.model} have mileage of {electric2.mileage} and Battery percentage : {electric2.battery_pct}%")

    try:
        electric3 = ElectricCar("  tesla" , "Model 4" , battery_pct=60)
        electric3.drive(-2)
        electric3.battery_pct = 150
    except:
        pass