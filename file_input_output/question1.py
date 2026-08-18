# create a new file "practice.txt" usingpython.Add the following data in it:
# hi everyone
# we are learning filei/o
# using java.
# I like programming in java.

with open("practice.txt","w") as f:
    f.write("Hi everyone\nwe are leaning file I\O\n")
    f.write("using java.\nI like programming in java.")
