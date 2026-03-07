#Take a 3-digit number and check if the sum of the first and last digit equals the middle digit. 
a=int(input("Enter the number: "))
b=int(input("Enter the number: "))
c=int(input("Enter the number: "))

if a+c==b:
    print("the sum of the first and last digit equals the middle digit. ")
else:
    print("the sum of the first and last digit is not equals the middle digit. ")
