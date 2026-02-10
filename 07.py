n = int(input("Enter a number: "))
if n == 0:
    print("1")
    exit()
factorial = 1
for i in range(n):
    factorial = factorial * (i+1)
print(factorial)