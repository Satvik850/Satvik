x = 5
y=3
print(id(x),id(y))
y +=1
print(id(x),id(y))
print("x,y")

list1 = [1,2,3,4,5]

list2 = [6,7,8,9,10]

print(id(list1),id(list2))
list1.append(11)
print(id(list1),id(list2))
print("list1,list2")
tuple1 = (1,2,3)
tuple2 = (4,5,6)
print(id(tuple1),id(tuple2))
tuple1 += (7,)
print(id(tuple1),id(tuple2))
print("tuple1,tuple2")
set1 = {1,2,3}
set2 = {4,5,6}
print(id(set1),id(set2))
set1.add(7)
print(id(set1),id(set2))
print("set1,set2")
dict1 = {'a':1,'b':2}
dict2 = {'c':3,'d':4}
print(id(dict1),id(dict2))
dict1['e'] = 5
print(id(dict1),id(dict2))
print("dict1,dict2")
print("End of the program")
print("Start of the program")
print("Immutable vs Mutable Objects in Python")
a = 10
b = 20
print(id(a), id(b))
b += 5
print(id(a), id(b))
print("a, b")
listA = [1, 2, 3]
listB = [4, 5, 6]
print(id(listA), id(listB))
listA.append(7)
print(id(listA), id(listB))