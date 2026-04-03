#Print only odd numbers from 1 to n recursively. 
def print_odd(n):
    if n == 0:
        return
    print_odd(n - 1)
    if n % 2 != 0:
        print(n)

# Input
n = int(input("Enter n: "))
print_odd(n)