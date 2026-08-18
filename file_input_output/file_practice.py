f = open("demo.txt", "r")

data = f.read(100)
print(data)
print(type(data))
f.close()
# NOW WE WILL USE WRITE MODE
f = open("demo.txt", "w")

f.write("i want to learn javascript tomorrow. 123") #file me pahle wala data hat ke ye bala data replace ho jayega because of W
print(data)

f.close

# NOW USES OF APPEND MODE
f = open("demo.txt", "a")

f.write("\n After that nodejs") # isse file ke new data me add hota jayega goto demo.txt file and check

f.close()

# NOW USING r+
f = open("demo.txt","r+") #r+ is basicallly using for overwrite in the file
f.write("shashi singh")
print(f.read())
f.close()

# using with

with open("demo.txt", "r") as f:
    data = f.read()
    print(data)

with open("demo.txt","w") as f:
    f.write("new data")