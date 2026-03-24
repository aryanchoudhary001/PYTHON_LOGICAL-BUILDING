# Print numbers whose digit sum is multiple of 3 (1–100)

for num in range(1, 101):
    temp = num
    digit_sum = 0

    while temp > 0:
        digit = temp % 10
        digit_sum += digit
        temp = temp // 10

    if digit_sum % 3 == 0:
        print(num)