# Take three numbers and check if they can form a Pythagorean triplet
a = int(input("Enter the number: "))
b = int(input("Enter the number: "))
c = int(input("Enter the number: "))

if a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a:
    print("It is a Pythagorean Triplet")
else:
    print("It is not a Pythagorean Triplet")