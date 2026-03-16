# Sum of first n terms of Fibonacci series

n = int(input("Enter number of terms: "))

a = 0
b = 1
sum = 0

for i in range(n):
    sum = sum + a
    c = a + b
    a = b
    b = c

print("Sum of first", n, "terms =", sum)

"""Easy Explanation

Fibonacci series starts with 0 and 1.

Each next number = sum of previous two numbers.

sum variable stores the total of Fibonacci numbers.

Loop runs n times to add the first n Fibonacci terms.

Example

Input:

Enter number of terms: 5

Fibonacci terms → 0 1 1 2 3

Output:

Sum of first 5 terms = 7
"""