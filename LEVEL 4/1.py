#Take a character and check if it is a letter, a digit, or neither.
ch=input("enter the number to check:")
if ('a'<=ch<='z') or ('A'<=ch<='Z'):
    print("it is a letter")
elif '0'<=ch<='9':
    print("it is a digit")
else:
    print("it is neither a digit nor a letter")
