#Print Fibonacci series up to n terms recursively
def fibonacci(a, b, n):
    if n == 0:
        return
    print(a, end=" ")
    fibonacci(b, a + b, n - 1)

# Input
n = int(input("Enter number of terms: "))

# Function call (starting with 0 and 1)
fibonacci(0, 1, n)