tuple1 = (1,2,3,2,31,1,3,2,3)
#res = tuple1.count(3)   #count how many times 3 is comimg in tuple
#res = tuple1.index(31)   #find index no. of 31
res = tuple1.index(3,4,8)   #slice 4 to 8 first then find 3
print('count of 3 in tupel is:', res)