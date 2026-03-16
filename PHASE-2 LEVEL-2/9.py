# Print Fibonacci series up to n terms

n = int(input("Enter number of terms: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    
"""Easy Explanation

Fibonacci series starts with 0 and 1.

Each next number = sum of previous two numbers.

Variables used:

a → first number

b → second number

c → next number

Example

Input:

Enter number of terms: 7

Output:

Fibonacci Series:
0 1 1 2 3 5 8"""