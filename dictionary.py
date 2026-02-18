student = {
    'name':'subham',
    'age':22,
    'course':'computer science'
}
# first side is key
# second is value
# all of them is item

print(student)

print(type(student))

student['grade']='A'

print(student)

# duplicate key is not allowed
student['grade']='A'

print(student)

print(student['age'])

# update

student['grade']='A+'

print(student)

del student['grade']

print(student)

course=student['course']

course_pop=student.pop('course')

print(course_pop)

key=student.keys()
values=student.values()
items=student.items()

print(key)
print(values)
print(items)