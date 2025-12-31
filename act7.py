class lambo:
    def speed(self):
        print("the max speed for most lambos is 305kph or 217 mph")
    def price(self):
        print("the average price for lambos are 500k")
    def colors(self):
        print("there are over 400 diffrent colors for a lambo")
class bmw:
    def speed(self):
        print("the max speed for a bmw is 250kph or 155mph")
    def price(self):
        print("the average price of a bmw is 60k - 100k")
    def colors(self):
        print("there are over 150 colors to chose form when buying a bmw")
l1 = lambo()
b1 = bmw()
for car in (l1,b1):
    car.speed()
    car.price()
    car.colors()