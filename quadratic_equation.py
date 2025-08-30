#############################################################
# FILE : quadratic_equation.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs2 2024
# DESCRIPTION : a function that helps to  find solutions for a
#quadratic equation with a discriminant ax**2 + bx + c = 0
#and another function which uses the first function in order t0
#ask the user to input the coefficients and get their results
#links that I used : https://he.wikipedia.org/wiki/%D7%9E%D7%A9%D7%95%D7%95%D7%90%D7%94_%D7%9E%D7%9E%D7%A2%D7%9C%D7%94_%D7%A9%D7%A0%D7%99%D7%99%D7%94
#############################################################

#finding solutions for a quadratic equation where a, b and c
#are real numbers. The equation is ax**2 + bx + c = 0
#importing math because it is a math equation with a discriminant
import math

def quadratic_equation(a, b, c):
    discriminant = (b ** 2) - (4 * a * c)
    if discriminant > 0: #therefore has two solutions
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return x1, x2

    elif discriminant == 0: #has one solution
        x = - b / (2 * a)
        return x, None #first the result, and then return none
    else: #dsicriminant < 0, therefore the equation has no solutions
        return None, None

#a function that asks the user to input the coefficients
#of a quadratic equation and prints the answer
def quadratic_equation_user_input():
    print("Insert coefficients a, b, and c: ", end='')
    parts = input().split()

    if len(parts) != 3:
        print("Enter exactly three numbers")
        return

    try:
        a = float(parts[0])
        b = float(parts[1])
        c = float(parts[2])

    except ValueError:
        print("Enter exactly three numbers")
        return

    if a == 0:
        print("The parameter 'a' may not equal 0")
        return #so that it does not become a linear equation

    x1 , x2 = quadratic_equation(a, b, c) #calling the earlier function
    if x1 != None and x2 != None: #meaning we have two real solutions
        print(f"The equation has 2 solutions: {x1} and {x2}")

    elif x1 != None and x2 == None: #meaning there is one real solution
        print(f"The equation has 1 solution: {x1}")

    elif x1 == None and x2 == None: #meaning we have no real solutions
        print("The equation has no solutions")


















