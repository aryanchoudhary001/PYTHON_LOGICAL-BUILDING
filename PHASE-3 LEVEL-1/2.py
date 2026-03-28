#Print numbers from n down to 1 using recursion. 
def print_desc(n):
    if n == 0:   # base case
        return
    print(n)
    print_desc(n - 1)   # recursive call

# Input from user
n = int(input("Enter a number: "))
print_desc(n)