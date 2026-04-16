print("Hello World!")
# comment instead of //
'''
multiple line comment like /* */
'''
x = 100
y=5.5
x = "hello"
print(x)
x=100+1
x=100/10
print(int(x))
x=100//10
print(x)
x=101%10

min_val = min([10,1,2,4,3,5])
print(min_val)
x=2**4
x=pow(2,5)

if x>10:
    x=5
    y=10
if x>10 and y<5:
    print("x greater than 10")
    y=10

if x>10 or y==10:
    print("10")

if x<0:
    x=0
elif x>10:
    x=0
else:
    x=100

for i in range(5):
    print(i)
lst= [1,2,3,4,5]
for i in range(1,len(lst), 2): # start at 1, end at length list, increment by 2
    print(i,lst[i])
# to go backwards-
for i in range(len(lst)-1, -1, -1): # start at the end end at -1 to include 0 and decrement by 1
    print(i,lst[i])

for i, val in enumerate(lst):
    print(i, val)
for int, dog in enumerate(lst):
    print(i,dog)

for val in lst:
    print(val)
num = 0
while num < 10:
    print(num)
    num+=1
#1
for i in range(1,21):
    if i%3 == 0:
        print(i)
#2
num = 1
sum = 0
while num<50:
    if num%2 == 0:
        sum = sum + num
    num+=1
print(sum)

#3
numbers = [5,8,2,15,10,3,7]
for num in numbers:
    if num > 5:
        print(num,end=" ")
print()

#4
numbers = [1,2,3,4,5]
running_sum = []
sum = 0
running_sum.append(numbers[0])
for i in range(1,len(numbers)):
    running_sum.append(numbers[i] + running_sum[i-1])
print(running_sum)

def hello():
    print("Hello World")
hello()

def greeting(name = "Alice"):
    print("Hello", name)
greeting("Bob")
greeting()

count = 0
def swap(lst = 0):
    tmp = lst[0]
    lst[0] = lst[len(lst)-1]
    lst[len(lst)-1] = tmp

lst = [0,3,8,4,5]
swap(lst)
print(lst)

demo = "Maddi's email address is"
email = "msears02@villanova.edu"
for c in demo:
    print(c)
last_char = email[-1]
print(last_char)

#slicing (#1 on the hw for last 4 characters)
email = "kmalone@villanova.edu"
# str[start:end]
domain = email[8:17] # up to and not incuding
# [8: ] automatically takes it to the end
username = email[:9]
print(domain)