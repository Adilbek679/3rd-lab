def temp(n):
    return (5 / 9) * (n - 32)
a = float(input("Enter temperature in Fahrenheit: "))
c = temp(a)
print(f"{a}F = {c} C")