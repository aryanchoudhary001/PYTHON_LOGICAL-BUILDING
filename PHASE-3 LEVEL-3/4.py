def is_palindrome(s):
    return s == s[::-1]

# Example
word = "madam"
if is_palindrome(word):
    print("Palindrome")
else:
    print("Not Palindrome")