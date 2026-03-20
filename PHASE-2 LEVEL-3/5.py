# Program to find LCM of two numbers using loop

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Take the greater number as starting point
lcm = a if a > b else b

while True:
    if lcm % a == 0 and lcm % b == 0:
        print("LCM is:", lcm)
        break
    lcm += 1