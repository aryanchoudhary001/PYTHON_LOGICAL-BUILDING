#Check whether a number is a perfect square
num = int(input("Enter a number: "))

if num >= 0:
    root = int(num ** 0.5)
    
    if root * root == num:
        print("The number is a perfect square.")
    else:
        print("The number is NOT a perfect square.")
else:
    print("Negative numbers cannot be perfect squares.")