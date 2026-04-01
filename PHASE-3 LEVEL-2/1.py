#Count the number of digits in a number recursively. 
def count_digits(n):
    # Base case
    if n == 0:
        return 0
    # Recursive case
    return 1 + count_digits(n // 10)

# Input
num = int(input("Enter a number: "))

# Handle negative numbers
num = abs(num)

# Special case for 0
if num == 0:
    print("Number of digits: 1")
else:
    print("Number of digits:", count_digits(num))