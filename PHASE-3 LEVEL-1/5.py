#Print sum of first n natural numbers recursively.
def sum_n(n):
    if n == 1:      # base case
        return 1
    
    return n + sum_n(n - 1)   # recursive case

# Input
n = int(input("Enter n: "))
result = sum_n(n)

print("Sum =", result)