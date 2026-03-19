#Print all numbers between a and b divisible by 7.
# Input from user
a = int(input("Enter starting number (a): "))
b = int(input("Enter ending number (b): "))

# Loop from a to b
for i in range(a, b + 1):
    if i % 7 == 0:
        print(i)