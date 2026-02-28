a=float(input("Enter the First Side:"))
b=float(input("Enter the second Side:"))
c=float(input("Enter the third Side:"))

if (a + b > c) and (a + c > b) and (c + b > a):
    print("this is a valid triangle")
    if a == b == c:
         print("triangle is equilateral")
    elif a==b or b==c or c==a:
        print("it is a isoceles")
    else:
        print("Triangle is Scalene.")
        
else:
    print("this is invalid triangle")



