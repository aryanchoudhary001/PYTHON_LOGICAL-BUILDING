# Program to take 5 numbers and sum only non-zero numbers

total = 0

for i in range(5):
    num = int(input("Enter a number: "))
    
    if num == 0:
        continue   # skip zero
    
    total = total + num

print("Sum of non-zero numbers =", total)