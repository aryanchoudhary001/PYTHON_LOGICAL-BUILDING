#Take two numbers and determine whether both are even, both are odd, or one is 
even and one is odd. 
num1=int(input("ENTER FIRST NUMBER: "))
num2=int(input("ENTER SECOND NUMBER: "))

if num1%2==0 and num2%2==0:
    print("Both numbers are even.")
elif num1 % 2 != 0 and num2 % 2 != 0:
    print("Both numbers are Odd.")
else:
    print("One number is Even and the other is Odd.1")