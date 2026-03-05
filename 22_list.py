#list can be changed
marks = [3,5,6,"harry", True]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])

print(marks[-3])  #negative index
print(marks[len(marks)-3])   #positive index
if 7 in marks:
    print("yes")
else:
    print("no")

if "arry" in "Harry":
    print("yes")