number = int(input("Enter a number: "))
digits = 0

for i in range (0, len(str(number))):
    digits = digits + 1

print(digits)