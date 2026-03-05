# Union of set (all values mix in both without repeating )
s1 = {1,2,5,6}
s2 = {3,6,7}
print("union values: ")
print(s1.union(s2))  # will merge s1 & s2 without repeating values
# s1.update(s2)
#print("updated s1 and s2")
#print(s1, s2)

# Intersection of set (common values in s1 & s2)
print("Intersection of s1 & s2")
print(s1.intersection(s2))

# Symmetric difference = Union - Intersection  (values that are not in common)

print(s1.symmetric_difference(s2))

# add new item
s1.add(0)
print("new s1: ",s1)

#update

#remove   (will raise error if item not available)
s1.remove(2)
print("removed 2: ",s1)

#discard   (will not raise error if item not available)
s1.discard(2)
print("discard 2: ",s1)

#pop   (pop up random value)
s1.pop()
print(s1)

#del   (will delete whole set)
del s1
print (s1)

#check if item
if 3 in s2:
    print("yes")
else:
    print("no")


