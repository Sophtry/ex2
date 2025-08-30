#############################################################
# FILE : shapes.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs2 2024
# DESCRIPTION : a function that asks the user to choose a shape
#to calculate the area for, asks relevant questions for input
#and then returns the area of said shape
#############################################################
import math

def shape_area():
    print("Choose shape (1=circle, 2=rectangle, 3=triangle): " , end='')
    choice = input()
    if choice == '1': #circle's area is pi*radius**2
        radius = float(input())
        area = math.pi * radius * radius
        return area

    elif choice == '2': #rectangle's area is one side*second side
        a = float(input())
        b = float(input())
        area = a*b
        return area

    elif choice == '3': #a triangle with same sides
        a = float(input())
        area = (math.sqrt(3)/4)*a**2
        return area
    else:
        return None

    




