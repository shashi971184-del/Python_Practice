#this is a method of set
#Adds an element
collection = set()
collection.add(1)#for adding the value into the set
collection.add(2)
collection.add(2)
collection.add(5)
collection.add((1,2,3))# this is a tuple
#collection.add([1,4,3])# this is a list
collection.add("apnacollege")
print(collection)
print()
#remove is a method of set
collection.remove(1)#for removing value from the set
print(collection)
#collection.remove(7) then we get error because 7 is not exist into the set