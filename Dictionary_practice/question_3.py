""" (Q)- WAP to enter marks of 3 subjects from the user and store  them in adictionary.
         start with an empty dictionary & add one by one. use subject name as key &marks
        as value. """
marks = {}
 
X = int(input("enter phy :"))
marks.update({"phy" : X})

X = int(input("enter che:")) 
marks.update({"che" : X})  
 
X = int(input("enter maths :"))
marks.update({"maths" : X})
print(marks)