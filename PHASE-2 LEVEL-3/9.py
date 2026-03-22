#Print first n terms of an arithmetic progression (a, d).
# Input values
a = int(input("Enter first term (a): "))
d = int(input("Enter common difference (d): "))
n = int(input("Enter number of terms (n): "))

# Print AP
print("Arithmetic Progression:")
for i in range(n):
    term = a + i * d
    print(term, end=" ")