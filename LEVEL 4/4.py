hour = int(input("Enter hour (0-23): "))
minute = int(input("Enter minutes (0-59): "))

if hour < 12:
    print("AM")
else:
    print("PM")