#Check whether a given integer is single-digit, double-digit, or multi-digit. 
num=int(input("enter the number to check the digit:"))
if 0<=num<10:
    print("single digit")
elif 10<=num<100:
    print("double digit")
else:
    print("multiple digit")