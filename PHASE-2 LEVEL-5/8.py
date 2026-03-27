#Print numbers in increasing and decreasing order in same function python code
def print_numbers(n):
    # Increasing order
    print("Increasing order:")
    for i in range(1, n+1):
        print(i, end=" ")

    print("\nDecreasing order:")
    # Decreasing order
    for i in range(n, 0, -1):
        print(i, end=" ")

# Example
num = int(input("Enter a number: "))
print_numbers(num)