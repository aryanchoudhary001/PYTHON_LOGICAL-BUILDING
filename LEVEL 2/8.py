#Take an alphabet character and check if it lies between ‘a’ and ‘m’ or ‘n’ and ‘z’. 
# Take character input
ch = input("Enter an alphabet: ")

# Convert to lowercase
ch = ch.lower()

# Check if it is a single character
if len(ch) == 1:
    
    if 'a' <= ch <= 'm':
        print("The alphabet lies between 'a' and 'm'.")
    
    elif 'n' <= ch <= 'z':
        print("The alphabet lies between 'n' and 'z'.")
    
    else:
        print("It is not an alphabet.")
        
else:
    print("Please enter only one character.")