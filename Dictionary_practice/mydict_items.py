#returns all(key,val)pairs as tuples
student={
       "name":"shashi",
       "subject":{
           "math":85,
           "physics":78,
           "chemistry":68,
       }
}
print(student.items())
print(list(student.items()))
print()
#if we want to print only one pair then
pairs = list(student.items())
print(pairs[0])