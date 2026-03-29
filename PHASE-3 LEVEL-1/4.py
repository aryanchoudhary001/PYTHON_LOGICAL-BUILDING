#Print only odd numbers from 1 to n recursively. 
def print_odd(n):
    if n < 1:
        return
    
    print_odd(n - 1)   # recursive call
    
    if n % 2 != 0:     # check if odd
        print(n)

# Input
n = int(input("Enter n: "))
print_odd(n)