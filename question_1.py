#wap to find the greatest of 3 numbers entered by the user
a = input("enter first number:")
b = input("enter second number:")
c = input("eneter third number:")
if(a>=b and a>=c):
    print("a is greatest",a)
elif(b>=c and b>=a):
    print("b is greatest",b)
else:
    print("c is greatest",c)