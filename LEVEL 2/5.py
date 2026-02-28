# Take the hour of the day (0–23) and print “Good Morning”, “Good Afternoon”, “Good 
Evening”, or “Good Night”.
hour=int(input("Take the hour of the day  "))
if 0<=hour<=23:
    if hour <=7:
        print("good morning")
    elif hour > 7 or hour < 12:
        print("good afternoon")
    else:
        print("good evening")
