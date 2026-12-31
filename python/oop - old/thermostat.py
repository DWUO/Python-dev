class SmartThermostat:

    room: str ="Living Room"
    temperature: float = 22.0

    def set_temperature( self , new_temp: float) -> float:
        if not isinstance(new_temp,(int, float)) or isinstance(new_temp,bool):
            raise TypeError("Invalid temp")
        if new_temp < 10.0 or new_temp > 35.0:
            raise ValueError("invalid temp")
        
        self.temperature = float(new_temp)
        return self.temperature

    def describe(self) -> str:
        return f"{self.room}:{self.temperature}"


if __name__ == "__main__":
    bedroom = SmartThermostat()
    bedroom.room = "Bedroom"
    bedroom.temperature = 25.0
    new_temp = bedroom.set_temperature(20.0)
    print(bedroom.describe())

    kitchen = SmartThermostat()
    kitchen.room = "Kitchen"
    kitchen.temperature = 29.0
    print(kitchen.describe())

    # new_temp = bedroom.set_temperature(18.0)
    # print(f"{bedroom.room} Temperature is: {new_temp}")