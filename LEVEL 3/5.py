#Check if a number is a multiple of 7 or ends with 7. 
num=int(input("enter the number to check: "))
if num%7==0 or num%10==7:
    print("number is divisible by 7 or ends with 7")
else:
    print("number is not divisible by 7 or ends with 7")