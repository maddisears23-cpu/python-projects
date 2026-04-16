a=[10,20,30,40,50]

a.append(50)
a.append(5)
a.append(6)
a.append(7)
print(a)

a.remove(50)
print(a)
a.pop()
print(a)
a.pop(2)
print(a)

a.sort()
print(a)
a.reverse()
print(a)

slice = a[2:5]
print(a,slice) # if you change a value in slice it won't change the original

b=a
print(a,b)
b[0] = 99
print(b)
print(a)
c=a.copy()
c=a[:]

a.append(50)
a.append(50)
print(a)
num50=a.count(50)
print(num50)

empty=[]
for i in range (1,len(a)-1): # or just use for val in a and use val in the if
    if a[i] >= 20 and a[i]<=100:
        empty.append(a[i])
print(empty)

empty=[]
print(empty)
# empty[0] = 100 will not work have to use append
empty = [0] * 5
print(empty) # this will print [0,0,0,0,0] which will give room to add values
empty[0] = 100
print(empty)

squares = []
for i in range(1,10):
    squares.append(i*i)
print(squares)
# list comprehension
squares = [val*val for val in range (1,10) if val % 2 == 0] # can add the if statement on the end
print(squares)

#dictionary
fav_foods={'Kathleen':'tacos','Steve':'pizza','Sabrina':'pasta','Gemma':'nachos','Colleen':'smoothie'}
print(fav_foods)
food = fav_foods['Kathleen']
print(food)
# food=fav_foods['dan'] - gives you an error
food=fav_foods.get('dan','none') #no error if not in the dictionary
print(food)

for key,value in fav_foods.items():
    print(key,value)

for key in fav_foods:
    print(key)

if 'Dan' in fav_foods:
    print("Dan's fav food is ", fav_foods['Dan']) #good way to do it so it can check for Dan
else:
    fav_foods['Dan']="cookies"
print(fav_foods)

aset={}
aset=set()
aset.add(1)
aset.add(2)
aset.add(3)
aset.add(3) # still shows {1,2,3}
print(aset)
no_dups=set([1,1,1,2,2,3,3,3])
print(no_dups)
