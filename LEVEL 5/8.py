# Take an integer (1–9999) and check if the sum of its digits is greater than the product of its digits.

n=int(input("enter the digit (1-9999)"))
sum=0
product=1
temp=n
while temp>0:
    digit = temp%10
    sum_digits += digit
    product_digits *= digit
    temp//10
if sum_digits > product_digits:
    print("Sum of digits is greater than product of digits")
else:
    print("Sum of digits is NOT greater than product of digits")