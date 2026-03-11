#Print the table of a given number (n × 1 to n × 10). 
n = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(n, "x", i, "=", n*i)
    i += 1