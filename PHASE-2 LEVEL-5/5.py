#Find the smallest and largest digit in a given number. 
# Input number
num = int(input("Enter a number: "))

# Convert to positive (in case of negative number)
num = abs(num)

# Initialize
smallest = 9
largest = 0

# Loop through digits
while num > 0:
    digit = num % 10   # get last digit
    
    if digit < smallest:
        smallest = digit
        
    if digit > largest:
        largest = digit
        
    num = num // 10   # remove last digit

# Output
print("Smallest digit:", smallest)
print("Largest digit:", largest)