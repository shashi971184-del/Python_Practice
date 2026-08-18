#using pop
list =[2,1,3,1]
list.pop(0)#its use for remove index from list
print(list)
list.pop(2)
print(list)
#using tup , tuple is just like list but in tuble, updation are not allowed
tup =(2,1,3,1,)
print(tup[0])
print(tup[1])
print(tup.count(1))
print(tup)
print(tup.index(2))#with the help of tup.index we can find the value of any index
print(tup[1:3])
print(tup[0:4])
print(tup[1:4])
print(tup[2:4])
print(tup[3:4])
print(tup[0:5])
#same as list slicing
marks = [85,94,76,63,48]
print(marks[1:4])
#insert method is applicable in list only not in tuple
list =[2,1,3]
print(tup[1:3])
