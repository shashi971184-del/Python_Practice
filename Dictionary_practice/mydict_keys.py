student = {
    "name":"shashi",
    "subject":{
        "phy":"88",
        "che":"78"
    }
}
print(student.keys())#it only find out student keys not nested dict
print()# this is nothing but escape one line to get the ouput 
print(list(student.keys()))#we could convert keys into list
print(len(student.keys()))#this is for calculate how many keys in in this dict