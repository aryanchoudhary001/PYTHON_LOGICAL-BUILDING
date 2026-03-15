# Print prime numbers from 1 to 100

num = 2

while num <= 100:
    i = 1
    count = 0

    while i <= num:
        if num % i == 0:
            count = count + 1
        i = i + 1

    if count == 2:
        print(num)

    num = num + 1
