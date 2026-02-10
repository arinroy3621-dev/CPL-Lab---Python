import math
n = int(input("Enter a number: "))
prime = False
for i in range(2,int(math.sqrt(n)) +1):
    if n % i == 0:
        prime = True
        break

if prime:
    print("Number is prime")
else:
    print("Number is not prime")