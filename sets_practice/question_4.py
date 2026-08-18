""" (Q) - figure out a way to store 9 & 9.0 as separate values in the set.
          ( you can take help of built-in data types)  """
values ={9,9.0}
print(values)
# we have to take one values as a string then we can solve it easily
values = {"9", 9.0}
print(values)
values1 ={9,"9.0"}
print(values1)
# now we can  solve it by using dictionary
values = {
    ("float",9.0),
    ("int",9)
}
print(values)