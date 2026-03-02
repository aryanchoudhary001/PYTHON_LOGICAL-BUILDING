#Take a 4-digit number and check if the first and last digits are equal. 
num = input("Enter the number: ")

if len(num) == 4:
    if num[0] == num[-1]:
        print("First and last digits are equal")
    else:
        print("First and last digits are not equal")
else:
    print("INVALID NO.")
    
    
    
""" SECOND METHOD
#num = int(input("Enter a 4-digit number: "))

first_digit = num // 1000        # Extract first digit
last_digit = num % 10            # Extract last digit

if first_digit == last_digit:
    print("First and last digits are equal.")
else:
    print("First and last digits are not equal.")
"""    
