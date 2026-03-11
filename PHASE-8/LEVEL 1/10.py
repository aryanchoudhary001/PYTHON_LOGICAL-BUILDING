# Print the product of digits of a given number. 
# Program to print product of digits of a number

n = int(input("Enter a number: "))

product = 1

while n > 0:
    digit = n % 10       # last digit निकालना
    product = product * digit
    n = n // 10          # last digit हटाना

print("Product of digits is:", product)