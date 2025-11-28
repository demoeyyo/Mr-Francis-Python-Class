def trapezium_area(a, b, h):
    return 0.5 * (a + b) * h

a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
h = float(input("Enter height: "))

print("Area of the trapezium:", trapezium_area(a, b, h))
