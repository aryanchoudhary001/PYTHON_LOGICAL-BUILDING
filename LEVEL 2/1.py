a=int(input("enterrr one side"))
b=int(input("enter 2nd side"))
c=int(input("enter 3rd side"))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("IT IS A VALID TRIANGLE") #TRUE
else:
    print("IT IS NOT A VALID TRIANGLE") #FALSE
    
