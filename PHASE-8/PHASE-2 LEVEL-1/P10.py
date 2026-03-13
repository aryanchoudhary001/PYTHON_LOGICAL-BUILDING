# Input number
#Print the product of digits of a given number.
num = int(input("Enter a number: "))

product = 1

# Loop through digits
while num > 0:
    digit = num % 10      # get last digit
    product = product * digit
    num = num // 10       # remove last digit

# Output
print("Product of digits:", product)