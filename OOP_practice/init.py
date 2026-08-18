# using init function
class student:
    name ="karan"
    def __init__(self, fullname): #ye jo constructor hai ye apne aap remove ho jaata hai or apne aap call ho jata hai
        self.name = fullname
        print("adding new student in database..")


s1 =student("karan")
print(s1.name) #karan

s2 = student("arjun")
print(s2.name)