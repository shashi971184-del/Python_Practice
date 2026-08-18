#insert the specified items to the dictionary
student={
       "name":"shashi",
       "subject":{
           "math":85,
           "physics":78,
           "chemistry":68,
       }
}
student.update({"city":"delhi"})
print(student)
print()
new_dict = {"name" : "khushi","age":19}
student.update(new_dict)
print(student)        