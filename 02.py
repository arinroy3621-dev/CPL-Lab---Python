entry = int(input("Enter the number of book entries, enter -1 to exit: "))
total_books = 0
while entry != -1:
    total_books = total_books + entry
    entry = int(input("Enter the number of book entries, enter -1 to exit: "))

print(f"The sum of all books entered is: {total_books}")

