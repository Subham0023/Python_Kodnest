str = "Kodnest"
print("Str=",str)
print("character at index 2 =",str[2])
# print("character at 10 = ",str[10]) #IndexError: string index out of range

# for -ve char
print("character at index -5 =",str[-5])

# string slicing
print(str[0:5])
print(str[2:])
print(str[:2])

# length

length = len(str)
print(length)

# uppercase

ustr = str.upper()
print(ustr)

# lowercase

lstr = str.lower()
print(lstr)

# find

print(str.find("nest"))

# replace

print(str.replace("nest","code"))

# split

strs = "mango,apple,grapes"

fruits = strs.split(",")

print(fruits)
print(type(fruits))

# join

joined = "-".join(fruits)

print(joined)
