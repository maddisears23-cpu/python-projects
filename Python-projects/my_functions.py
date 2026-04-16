# Maddi Sears

# this function will take the max and min numbers of the list and subtract them,
# and then multiply them by the number of elements in the list
def minminusmax(nums):
    subtraction = max(nums) - min(nums)
    return subtraction * len(nums)

nums = [7, 8, 4, 3, 15, 17, 3]
print(minminusmax(nums))
nums = [4, 5, 6, 7, 8, 9, 12, 18]
print(minminusmax(nums))
nums = [3, 6, 12, 10, 6, 19, 24, 34]
print(minminusmax(nums))

# This function will take all of the multiples of 3 till a certain number and add them to a list
newlist = []
def threes(num):
    for i in range(num):
        if i % 3 == 0: 
            newlist.append(i)
    return newlist

num = 50
print(threes(num))
num = 70
print(threes(num))
num = 36
print(threes(num))

# All 6 tests pass