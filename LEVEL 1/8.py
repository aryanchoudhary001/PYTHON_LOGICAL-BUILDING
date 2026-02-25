#Take a temperature value and print “Cold”, “Warm”, or “Hot” using range conditions.
temp = float(input("Enter temperature: "))

if temp < 15:
    print("Cold")
elif temp >= 15 and temp <= 30:
    print("Warm")
else:
    print("Hot")