#Print the sum of all even numbers up to n.
n = int(input("Enter a number: "))
i = 2
sum = 0

while i <= n:
    sum = sum + i
    i += 2

print("Sum of even numbers =", sum)