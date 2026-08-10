#Finding the distance between two points in a grid

x1 = int(input("Enter x1:")) #Ask the user to input first coordinate
y1 = int(input("Enter y1:"))

x2 = int(input("Enter x2:")) #Ask the user to input second coordinate
y2 = int(input("Enter y2:"))

import math #Using this unlocks the built in math module for advanced mathematical functions

Distance = math.sqrt(pow(x2 - x1, 2) + pow(y2 - y1, 2)) #Translation of the mathematical equation
distance = round(Distance, 2) #Rounds off the total Distance to two decimal places

print ("The distance between the points is:", + distance) #Prints the final distance

#Using a library is more practical because it saves time, prevents errors, and uses faster tested code