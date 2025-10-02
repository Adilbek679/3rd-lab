import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(f"x = {self.x}, y = {self.y}")

    def move(self, new_x, new_y):
        self.x = new_x
        self.y = new_y

    def dist(self, other_point):
        return math.sqrt((self.x - other_point.x) ** 2 + (self.y - other_point.y) ** 2)


p1 = Point(15, 7)
p2 = Point(24, 24)

p1.show()                 
p1.move(432, 13)         
p1.show()                 

print("Расстояние:", p1.dist(p2)) 
