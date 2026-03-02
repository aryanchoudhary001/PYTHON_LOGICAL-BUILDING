#Take coordinates (x, y) and determine which quadrant the point lies in.
x=int(input("enter the x coordinate: "))
y=int(input("enter the y coordinate: "))

if x>0 and y>0:
    print("point lies in First quadrant.")
elif x<0 and y>0:
    print("point lies in second quadrant.")
elif x<0 and y<0:
    print("point lies in Third quadrant.")
elif x>0 and y<0:
    print("point lies in fourth quadrant.")
elif x==0 and y==0:
    print("point lies in origin.")
elif x==0:
    print("point lies on y axis.")
elif y==0:
    print("point lies on x axis.")
    