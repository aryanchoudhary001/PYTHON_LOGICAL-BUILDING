#Print Fibonacci series up to n terms recursively. 
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Input
n = int(input("Enter number of terms: "))

# Print series
for i in range(n):
    print(fibonacci(i), end=" ")