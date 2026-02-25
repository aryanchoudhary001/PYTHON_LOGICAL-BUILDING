#Take three numbers and print the largest.

a=int(input("enter the first number:"))
b=int(input("enter the second number"))
c=int(input("enter the third number"))
if a>b and a>c:
    print("a is the largest element")
elif b>a and b>c:
    print("b is the largest element")
else:
    print("c is the largest element")