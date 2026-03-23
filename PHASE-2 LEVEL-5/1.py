# Print numbers from 1 to 100 whose sum of digits is even

for num in range(1, 101):
    temp = num
    digit_sum = 0

    # find sum of digits
    while temp > 0:
        digit = temp % 10
        digit_sum += digit
        temp //= 10

    # check if sum is even
    if digit_sum % 2 == 0:
        print(num)