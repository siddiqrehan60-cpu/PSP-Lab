# Print Odd Numbers in a Given Range
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print("Odd numbers:")
for number in range(start, end + 1):
    if number % 2 != 0:
        print(number, end=" ")
print()
