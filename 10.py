
n = int(input("Enter the number: "))
if n == 0:
    print("0")
    exit()
if n == 1:
    print("1")
    exit()

n1 = 0
n2 = 0
n3 = 0
fibo = 1

for i in range(n):
    fibo = fibo + n2
    n3 = n2
    n2 = n1
    n1 = fibo
    print(fibo, end=", ")





