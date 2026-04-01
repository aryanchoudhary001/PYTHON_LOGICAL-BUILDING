#Find sum of digits of a number recursively.
def sum_of_digits(n):
    # Base case
    if n == 0:
        return 0
    # Recursive case
    return (n % 10) + sum_of_digits(n // 10)

# Input
num = int(input("Enter a number: "))

# Handle negative numbers
num = abs(num)

# Output
print("Sum of digits:", sum_of_digits(num))