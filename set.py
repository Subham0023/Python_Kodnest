# set doesn't allows duplicates to be stored in it
set={1,2,2,3,3,3,4,5}

print(set)

print(type(set))

set.add(233)

print(set)

set.remove(3)

print(set)

set_a={1,2,3,4,5,6}

set_b={6,7,8,9,10,10}

union=set_a.union(set_b)

print(union)

intersection=set_a.intersection(set_b)

print(intersection)

diff=set_a.difference(set_b)

print(diff)

# not available in set
# print(set[1])

