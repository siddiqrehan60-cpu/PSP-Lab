# Power Using Recursion
def power(base, exponent):
    if exponent == 0:
        return 1
    if exponent < 0:
        return 1 / power(base, -exponent)
    return base * power(base, exponent - 1)

base = float(input("Enter the base: "))
exponent = int(input("Enter the integer exponent: "))

if base == 0 and exponent < 0:
    print("Zero cannot be raised to a negative power.")
else:
    print("Result =", power(base, exponent))
