# into dictionary- "key":values
student={
       "name":"shashi",
       "subject":{
           "math":85,
           "physics":78,
           "chemistry":68,
       }
}
print(student.values())#it prints all the keys in the dict including nested dict
print(student.keys())# it print only keys of dict
print()
print()
print(list(student.values()))
print(list(student.keys()))