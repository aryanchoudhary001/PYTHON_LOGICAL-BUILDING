# Program to print sum of all odd numbers up to n

# Take input from user
n = int(input("Enter a number: "))

# Variable to store sum
total = 0

# Loop from 1 to n
for i in range(1, n + 1):
    
    # Check if number is odd
    if i % 2 != 0:
        total = total + i

# Print result
print("Sum of odd numbers up to", n, "is:", total)