# combination of key value pairs is dictionary
#ordered collection

# dic = {
#     1: "harry",
#     2: "shubham",
#     3: "zakir",
#     4: "neha"
# }

# print(dic[2])

info = {'name':'karan', 'age':19, 'eligible':True}
print(info)
print(info['name'])
print(info.get('eligible'))

print(info.keys())

print(info.items())
for key, value in info.items():
    print(f"this is corresponding to key {key} is {value}")