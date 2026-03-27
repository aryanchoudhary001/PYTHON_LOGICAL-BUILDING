# Recursive function to print numbers from 1 to n

def print_numbers(n):
    if n == 0:
        return
    print_numbers(n - 1)   # recursive call
    print(n)               # print after recursion

# Input
n = int(input("Enter a number: "))
print_numbers(n)