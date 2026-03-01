#Take a month number (1–12) and print the number of days in that month (ignore leap years)
# Take month number input
month = int(input("Enter month number (1-12): "))

if month == 1:
    print("31 days")
elif month == 2:
    print("28 days")
elif month == 3:
    print("31 days")
elif month == 4:
    print("30 days")
elif month == 5:
    print("31 days")
elif month == 6:
    print("30 days")
elif month == 7:
    print("31 days")
elif month == 8:
    print("31 days")
elif month == 9:
    print("30 days")
elif month == 10:
    print("31 days")
elif month == 11:
    print("30 days")
elif month == 12:
    print("31 days")
else:
    print("Invalid month number!")