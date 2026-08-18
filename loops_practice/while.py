# print 5times Hello
i = 1
while i <= 5:
    print("Hello",i)
    i += 1
    
    #print 1 to 5
i = 1
while i <= 5:
    print(i)
    i += 1

    #print 5 to 1 
i = 5
while i >= 1:
    print(i)
    i -= 1

    print()# this is for create a empity line 
    #print multiplication table of a number n.
i = 1
while i <=10:
    print(3*i)
    i += 1

    #print multiplication table of a number n. by another method
    i = 3
    while i <=30:
        print(i)
        i += 3

    #taking input from user to print table.
n = int(input("enter a number:"))
i = 1
while i <= 10:
        print(n*i)
        i += 1
        #now we will try to solve taking input from user in another method
n = int(input("enter a number:"))
i = n
while i <= 10 * n:
        print(i)
        i += n
