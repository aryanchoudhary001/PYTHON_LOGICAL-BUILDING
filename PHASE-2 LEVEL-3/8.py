# Program to check Strong Number

n = int(input("Enter a number: "))
temp = n
sum_fact = 0

while temp > 0:
    digit = temp % 10
    
    # find factorial of digit
    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i
    
    sum_fact = sum_fact + fact
    temp = temp // 10

# check condition
if sum_fact == n:
    print(n, "is a Strong Number")
else:
    print(n, "is NOT a Strong Number")