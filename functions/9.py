import math

def sphere_volume(radius):
    return (4/3) * math.pi * (radius ** 3)

x = float(input())
print(sphere_volume(x))  
