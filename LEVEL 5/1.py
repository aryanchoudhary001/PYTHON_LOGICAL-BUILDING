#Take coordinates (x, y) and check if the point lies on the X-axis, Y-axis, or at the origin.
x=int(input("Enter the x coordinate: "))
y=int(input("Enter the y coordinate: "))
if x == 0 or y == 0:
    print("point lies on the origin.")
elif x == 0:
    print("point lies on y coordinate.")
elif y == 0:
    print("point lies on x coordinate")
else:
    print("point does not lies on any axis.")