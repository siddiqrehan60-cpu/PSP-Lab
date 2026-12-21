# Sum of Digits Using Recursion
def sum_of_digits(number):
    number = abs(number)
    if number == 0:
        return 0
    return (number % 10) + sum_of_digits(number // 10)

number = int(input("Enter an integer: "))
print("Sum of digits =", sum_of_digits(number))
