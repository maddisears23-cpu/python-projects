#Use Python to implement the following functions. Use the back of the sheet if you run out of space. (You will be given more space on the actual exam).

def not_string(str): 
    if str[0:3] == "not":
        return str
    else:
        return "not" + str

def swap(lst): 
    if len(lst) == 0:
        return lst
    min = min(lst)
    min_index = lst.index(min)
    lst[0], lst[min_index] = lst[min_index], lst[0]
    return lst


def count_spaces(string): 
    return sum(1 for char in string if char == ' ')

string1 = "to be or not to be"
print(count_spaces(string1))

def sum67(nums):
    if len(nums) == 0:
        return 0
    total = 0
    i = 0 
    while i < len(nums):
        if nums[i] == 6:
                # Skip until we find a 7
            while nums[i] != 7:
                i += 1
            i += 1  # Skip the 7 itself
        else:
            total += nums[i]
            i += 1
        
        return total
    '''
Return the sum of the numbers in the array, except ignore sections of numbers starting with a 6 and extending to the next 7
(every 6 will be followed by at least one 7).
Return 0 for no numbers.
sum67([1, 2, 2]) → 5
sum67([1, 2, 2, 6, 99, 99, 7]) → 5 sum67([1, 1, 6, 7, 2]) → 4
'''

def minmaxdiff(nums):
    if len(nums) > 0:
        return max(nums) - min(nums)
    """
Given an array length 1 or more of ints, return the difference between the largest and smallest values in the array.
minmaxdiff([1,2,3,4,5]) returns 4
"""

"""
Part 2 Classes
1. Create a class called Car in a file called car.py
The class Car should have the following instance variables:
• color - this is the color of the car
• engine_type - this is the type of engine the car has
• gas_tank - keeps track of how many gallons of gas are in the tank
• odometer - keeps track of the car mileage
The Car class should have the following class methods:
• __init__ - the init method should have the color, engine_type, gas_tank, and odometer as parameters to initialize the car.
• __str__ - the str method should return the color of the car concatenated with the engine type of the car.
• drive - if the engine type is “4_cylinder” then drive should reduce the gas_tank by 3 
gallons and increase the odometer value by 90 miles. If the engine type is “V8” then the
drive method should reduce the gas_tank by 4 gallons and increase the odometer by 50 miles.
• get_gas_tank - returns the number of gallons of gas left in the car.
• get_odomoter - returns the mileage of the car
2. Create three car objects and store them in a list.
Call the class methods on the first and second cars. The first and second cars are stored in index 0 and 1 of the list.
"""