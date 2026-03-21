# Program to find sum of factors of a number

n = int(input("Enter a number: "))
sum_factors = 0

for i in range(1, n + 1):
    if n % i == 0:   # check if i is a factor
        sum_factors = sum_factors + i

print("Sum of factors of", n, "is:", sum_factors)