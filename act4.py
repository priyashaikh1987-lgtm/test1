import math
class circle:
    def __init__(self,r):
        self.r = r
        self.area = math.pi*(r**2)
        self.circirfrence = math.pi*(r*2)
    def __str__(self):
        return f"circle with radius {self.r} has area {self.area} and cirfrence {self.circirfrence:.2f}"
c = circle(int(input("plese enter a radoius to find its area and cirfrence: ")))
print(c)