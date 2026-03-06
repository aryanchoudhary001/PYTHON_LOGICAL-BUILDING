#Take two numbers and check if both are positive and their sum is less than 100.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > 0 and b > 0 and (a + b) < 100:
    print("Both numbers are positive and their sum is less than 100")
else:
    print("Condition not satisfied")