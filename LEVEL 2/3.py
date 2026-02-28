# Take marks input
marks = float(input("Enter marks (0-100): "))

# Check valid range
if marks < 0 or marks > 100:
    print("Invalid marks! Please enter between 0 and 100.")
else:
    if marks >= 90:
        print("Grade: A")
    elif marks >= 75:
        print("Grade: B")
    elif marks >= 60:
        print("Grade: C")
    elif marks >= 40:
        print("Grade: D")
    else:
        print("Grade: F")