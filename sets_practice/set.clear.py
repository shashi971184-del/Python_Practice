#empties the set
collection = set()
collection.add(1)
collection.add(2)
collection.add(2)
collection.add(5)
collection.add((1,2,3))# this is a tuple
collection.add("apnacollege")
print(collection)
print(len(collection))
#when we use clear method
collection.clear()
print(collection)
print(len(collection))