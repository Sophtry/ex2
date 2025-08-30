#############################################################
# FILE : largest_and_smallest.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs2 2024
# DESCRIPTION :a simple function that determines
# the powers of the avengers (largest, smallest)
#and another function that checks the first function
#and returns a boolean value (True or False)
#############################################################

#creating a function that determines the powers of the avengers
def largest_and_smallest(num1, num2, num3):
    #finding the largest
    if num1 >= num2 and num1 >= num3:
        largest = num1
    elif num2 >= num1 and num2 >= num3:
        largest =  num2
    else:
        largest = num3

    #finding the smallest
    if num1 <= num2 and num1 <= num3:
        smallest = num1
    elif num2 <= num1 and num2 <= num3:
        smallest = num2
    else:
        smallest = num3

    return (largest, smallest)


#a function that checks the previous functions' trustworthiness by
#running 5 different tests and returning results based
#on boolean values
def check_largest_and_smallest():
    result1 = largest_and_smallest(17,1,6)#calling the function
    if result1 != (17, 1):
        return False

    result2 = largest_and_smallest(1, 17,6)
    if result2 != (17,1):
        return False

    result3 = largest_and_smallest(1, 1, 2)
    if result3 != (2,1):
        return False

    #a case where all of the powers are the same
    result4 = largest_and_smallest(20, 20, 20)
    if result4 != (20,20):
        return False

     #a case where there a big numbers
    result5 = largest_and_smallest(105, 202, 500)
    if result5 != (500,105):
        return False

    else: return True







