#Print all numbers from 1–n whose binary representation has an even number of 1s. 
n = int(input("Enter n: "))

for i in range(1, n + 1):
    num = i
    count = 0
    
    # Count number of 1s in binary
    while num > 0:
        if num % 2 == 1:
            count += 1
        num = num // 2
    
    # Check if count of 1s is even
    if count % 2 == 0:
        print(i)