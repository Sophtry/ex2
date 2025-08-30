#############################################################
# FILE : calculate_mathematical_expression.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs2 2024
# DESCRIPTION : a function that executes mathematical operations
#between two numbers and a second function that sues the first function
# to receive math expressions as a string
#############################################################

# creating a function that allows math operation to happen
# between two numbers
def calculate_mathematical_expression(num1, num2, operator):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == ':':
        if num2 != 0:
            return num1 / num2
        else:
            return None #can not be divided by zero
    else:
        return None #invalid operator



#creating a function that receives math expressions as a str
def calculate_from_string(expression):
    components = expression.split()
    if len(components) != 3:  #checking that it was split into 3 parts
        return None

    try:
      num1 = float(components[0])
      operator = components[1]
      num2 = float(components[2])
    except :
        return None #in the case that it fails to convert to float

    if operator not in ['+', '-', '*', ':']:
        return None #ensure that the operators are valid

    return calculate_mathematical_expression(num1, num2, operator)

