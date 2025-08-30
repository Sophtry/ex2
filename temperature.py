#############################################################
# FILE : temperature.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs2 2024
# DESCRIPTION : a function that receives a threshold and three temperatures
#and returns whether two out of three of them is higher than the threshold
#as a True boolean value else, False
#############################################################
#creating a function that receives measurements for three days
#and a certain threshold value, and returns whether on two out of
#three days the temperature was higher than the threshold

def is_vormir_safe(threshold, num2, num3, num4):
    count = 0 #starting point
    if num2 > threshold: #checking if the temperature is higher than the threshold
        count += 1 #if so, we add 1 to our count (1/3)
    if num3 > threshold:
        count += 1
    if num4 > threshold:
        count += 1

    if count >= 2: #meaning, if two temps were higher than the threshold
        return True
    else:
        return False #less than two temps were higher than the threshold


