#return the key according to value 
student={
       "name":"shashi",
       "subject":{
           "math":85,
           "physics":78,
           "chemistry":68,
       }
}
#print(student("name2")) #error, beacuse name2 does't exist in dict
print(student.get("name2")) #not error -> None
print("shahsi singh")#after getting error we find out other output this is the advantage of .get method