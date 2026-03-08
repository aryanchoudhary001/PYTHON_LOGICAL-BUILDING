#Take two dates (day and month) and determine which one comes first in the Calender
# Take first date
d1 = int(input("Enter first day: "))
m1 = int(input("Enter first month: "))

# Take second date
d2 = int(input("Enter second day: "))
m2 = int(input("Enter second month: "))

# Compare dates
if m1 < m2:
    print("First date comes first in the calendar")
elif m1 > m2:
    print("Second date comes first in the calendar")
else:
    if d1 < d2:
        print("First date comes first in the calendar")
    elif d1 > d2:
        print("Second date comes first in the calendar")
    else:
        print("Both dates are the same")