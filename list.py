list=["subham","subh","sub","su"]

print(list)

print(type(list))

print(list[0])

list.append("hello")

print(list)

list.insert(1,"wow")

print(list)

print(list.pop())

list.remove("wow")

print(list)

del list[2]

print(list)

# it can store any time of data
list.append(100)

print(list)

# ValueError: list.remove(x): x not in list
# list.remove(10)

# "del list" : can delete the complete list 


list1=[10,23,334,5656,432,23423,5563]

print(list1[2:5])
# 2 is inclusive and 5 is exclusive

print(len(list1))

print(list1[1:7:2])

print(list1[:5:])

print(list1[1::2])

print(list1[::2])


