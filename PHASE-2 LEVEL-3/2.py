#Print cubes of numbers from 1 to n. 
# Input from user
n = int(input("Enter a number: "))

# Loop from 1 to n
for i in range(1, n + 1):
    cube = i ** 3
    print("Cube of", i, "=", cube)