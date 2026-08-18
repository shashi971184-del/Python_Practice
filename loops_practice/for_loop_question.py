""" (Q-1):- print the element of the following list using a loop:
          [1, 4, 9, 25, 36, 49, 64, 81, 100]"""
list = [1, 4, 9, 25, 36, 49, 64, 81, 100]

for val in list:
    print(val)

""" (Q-2):- search for a number X in this tuple using loop:
           [1, 4, 9, 25, 36, 49, 64, 81, 100]  """
list = [1, 4, 9, 25, 36, 49, 64, 81, 100, 49]
X = 49

idx = 0
for val in list:
    if(val == 49):
        print("number found at index", idx)
    idx += 1