# Print squares of numbers from 1 to n

n = int(input("Enter a number: "))

for i in range(1, n + 1): #We use n + 1 in range(1, n + 1) because in Python the range() function does not include the last number.
    square = i * i
    print("Square of", i, "=", square)