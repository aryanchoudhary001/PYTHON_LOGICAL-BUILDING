#Take day and month and check if it forms a valid calendar date (ignoring leap years).
day = int(input("Enter day: "))
month = int(input("Enter month: "))
if month < 1 or month > 12:
    print("invalid date") 
elif month in [1,3,5,7,8,10,12] and 1 <= day <= 31:
    print("Valid date")

elif month in [4,6,9,11] and 1 <= day <= 30:
    print("Valid date")

elif month == 2 and 1 <= day <= 28:
    print("Valid date")

else:
    print("Invalid date")