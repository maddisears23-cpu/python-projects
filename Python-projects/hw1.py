# Maddi Sears

def last_4_doubled(string):

    lastfour = string[-4:]
    return lastfour * 2

def has_789(nums):

    for i in range(len(nums)):
        if nums[i] == 7 and nums[i+1] == 8 and nums[i+2] == 9:
            return True
    return False


def count_x_o(string):
    
    count = 0
    for i in range(len(string)-1):
        if string[i] == 'x' and string[i+2] == 'o':
            count +=1
    return count
            

def samesunmoon(string):
    
    suncount = 0
    mooncount = 0
    for i in range(len(string)-1):
        if string[i] == 's' and string[i+1] == 'u' and string[i+2] == 'n':
            suncount +=1
        elif string[i] =='m' and string[i+1] == 'o' and string[i+2] == 'o' and string[i+3] == 'n':
            mooncount +=1
    if mooncount == suncount:
        return True
    else:
        return False
    

def trimmed_average(nums):
    
    addition = 0
    count = 0
    nums.remove(min(nums))
    nums.remove(max(nums))
    for num in nums:
        addition = addition + num
        count +=1
    return addition//count


# Test functions - Do not modify these.
assert last_4_doubled("HelloThere") == 'herehere', 'last_4_doubled("HelloThere") expected herehere'
print("Test 1 for last_4_doubled passed")
assert last_4_doubled("abcdefgh") == 'efghefgh', 'last_4_doubled("abcdefgh") expected efghefgh'
print("Test 2 for last_4_doubled passed")
assert last_4_doubled("ComputerScience") == 'enceence', 'last_4_doubled("ComputerScience") expected enceence'
print("Test 3 for last_4_doubled passed")
print("-" * 20)

assert has_789([7, 7, 8, 9, 7]) is True, '[7, 7, 8, 9, 7] has 789'
print("Test 1 for has_789 passed")
assert has_789([7, 7, 8, 1, 9]) is False, '[7, 7, 8, 1, 9] does not have 789'
print("Test 2 for has_789 passed")
assert has_789([7, 7, 8, 7, 8, 9]) is True, '[7, 7, 8, 7, 8, 9] has 789'
print("Test 3 for has_789 passed")
print("-" * 20)

assert count_x_o("x-ox_ox.o") == 3, 'x-ox_ox.o has 3'
print("Test 1 for count_x_o passed")
assert count_x_o("xxox.o") == 2, 'xxox.o has 2'
print("Test 2 for count_x_o passed")
assert count_x_o("xrooo") == 1, 'xrooo has 1'
print("Test 3 for count_x_o passed")
print("-" * 20)

assert samesunmoon("sunmoon") is True, 'sunmoon has same sun/moon count'
print("Test 1 for samesunmoon passed")
assert samesunmoon("sunlightmoon") is True, 'sunlightmoon has same sun/moon count'
print("Test 2 for samesunmoon passed")
assert samesunmoon("sunmoonmoon") is False, 'sunmoonmoon does not have same sun/moon count'
print("Test 3 for samesunmoon passed")
print("-" * 20)

assert trimmed_average([1, 2, 3, 4, 100]) == 3, 'average [1, 2, 3, 4, 100] is 3'
print("Test 1 for trimmed_average passed")
assert trimmed_average([1, 1, 5, 5, 10, 8, 7]) == 5, 'average [1, 1, 5, 5, 10, 8, 7] is 5'
print("Test 2 for trimmed_average passed")
assert trimmed_average([-10, -4, -2, -4, -2, 0]) == -3, 'average [-10, -4, -2, -4, -2, 0] is -3'
print("Test 3 for trimmed_average passed")
print("-" * 20)
print("All tests passed! Great job!")