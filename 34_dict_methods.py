#python 3.7 onwards ordered
ep1 = {122:45 ,123:89 ,567:69, 678:69}
ep2 = {222:67, 566:90}

ep1.update(ep2)
print(ep1)

ep1.clear()
print(ep1)  #will print empty dict

empt = {}
print(empt)

ep1.pop(122)
print(ep1)

ep1.popitem()   #pop last element
print(ep1)

del ep1[122]
print(ep1)