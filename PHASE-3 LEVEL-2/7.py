#Calculate power of a number (xⁿ) using recursion. 
def power(x, n):
    if n == 0:        # base case
        return 1
    else:
        return x * power(x, n - 1)   # recursive call

# input
x = int(input("Enter base (x): "))
n = int(input("Enter exponent (n): "))

# output
print("Result:", power(x, n))