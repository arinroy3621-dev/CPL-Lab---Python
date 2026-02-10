n = int(input("Enter a number: "))
n_copy = n
if n < 0: if_neg = True
else: if_neg = False
n = abs(n)

reversed_ = 0

while n != 0 :
    digit = n % 10
    reversed_ = reversed_ * 10 + digit
    n //= 10

if if_neg: reversed_ = -reversed_

if n_copy == reversed_:
    print("The number is palindrome ")
else:
    print("The number is not palindrome")