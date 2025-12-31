class vehicle:
    def __init__(self,sc):
        self.sc = sc
    def fare(self):
        base_fare = self.sc*100
        total_fare = base_fare+(0.10*base_fare)
        return total_fare
class bus(vehicle):
    def __init__(self,sc):
        super().__init__(sc)
v = vehicle(1)
b = bus(50)
print("amount of vehicles is ",v.fare())
print("the price for the fare is ",b.fare())