#write to ask the user to enter names of their 3favourite movies & store them in a list
movies =[]
mov1 = input("enter 1st movies:")
mov2 = input("enter 2nd movies:")
mov3 = input("enter 3rd movies:")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)
#we can also do like this
movies =[]
mov = input("enter 1st movies:")
movies.append(mov)
mov = input("enter 2nd movies:")
movies.append(mov)
mov = input("enter 3rd movies:")
movies.append(mov)
print(movies)
