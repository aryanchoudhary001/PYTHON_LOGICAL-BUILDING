#Print a square of stars recursively (n×n). 
def print_row(n):
    if n == 0:
        return
    print("*", end=" ")
    print_row(n - 1)

def print_square(n):
    if n == 0:
        return
    print_row(n)
    print()  # move to next line
    print_square(n - 1)

# Input
n = int(input("Enter n: "))
print_square(n)