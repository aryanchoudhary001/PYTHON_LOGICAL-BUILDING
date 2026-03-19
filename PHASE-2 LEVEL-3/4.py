#Find HCF (GCD) of two numbers using loops.
# Input from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

hcf = 1

# Find smallest number
small = a if a < b else b

for i in range(1, small + 1):
    if a % i == 0 and b % i == 0:
        hcf = i

print("HCF =", hcf)