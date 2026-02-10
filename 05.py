n = int(input("Enter a number: "))
if n < 0: if_neg = True
else: if_neg = False
n = abs(n)
reversed_ = 0
counter = len(str(n))

while n != 0 and counter > 0 :
    digit = n % 10
    reversed_ = reversed_ * 10 + digit
    n //= 10
    counter = counter - 1

if if_neg: reversed_ = -reversed_
print(reversed_)