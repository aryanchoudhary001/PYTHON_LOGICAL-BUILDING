#Print the sum of all odd digits and even digits separately in a number.

def sum_odd_even_digits(n):
    odd_sum = 0
    even_sum = 0

    while n > 0:
        digit = n % 10

        if digit % 2 == 0:
            even_sum += digit
        else:
            odd_sum += digit

        n = n // 10

    print("Sum of even digits:", even_sum)
    print("Sum of odd digits:", odd_sum)


# Input
num = int(input("Enter a number: "))
sum_odd_even_digits(num)