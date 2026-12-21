# Product of Digits
number = abs(int(input("Enter an integer: ")))

if number == 0:
    product = 0
else:
    product = 1
    while number > 0:
        product *= number % 10
        number //= 10

print("Product of digits =", product)
