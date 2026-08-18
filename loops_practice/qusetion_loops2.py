"""(Q)- search for a number X in this tuple using loop: """

nums= (1,4,9,16,25,36,49,64,81,100,36,78)

X = 36

i = 0# intialization
while i < len(nums):
    if(nums[i] == X):
        print("found at idx", i)
    else:
        print("finding...")
    i += 1