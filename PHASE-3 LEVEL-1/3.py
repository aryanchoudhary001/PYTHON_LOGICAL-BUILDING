#Print only even numbers from 1 to n recursively. 
def print_even(n):
    if n < 2:   # base case
        return
    
    print_even(n - 1)   # recursive call
    
    if n % 2 == 0:
        print(n)

# Input from user
n = int(input("Enter a number: "))
print_even(n)