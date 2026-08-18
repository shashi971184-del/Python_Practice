""" continue :- terminates execution in the current 
iteration & continues execution of the loop with the next iteration """
i = 0
while i <=5:
    if(i == 3):
       i += 1 # iska matlab 3 jb aayega to usko escape kr ke 4 se continue hota rahega
       continue  #its means its skip 3 only then continue 
    print(i)
    i += 1
    print()
    #for skip even number only
i = 1
while i <= 10:
        if(i%2 == 0):
            i += 1
            continue #skip
        print(i)
        i += 1
#for skip odd number
i = 1
while i <= 10:
        if(i%2 != 0):
            i += 1
            continue #skip
        print(i)
        i += 1
#