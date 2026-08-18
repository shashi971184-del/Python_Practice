##break:-used to terminate the loop when encountered.

i = 1
while i <=5:
    print(i)
    if(i == 3):
        break
    i += 1

print("end of loop")
print()


#find 36 in the following list when 36 get, then we should no further run code, we can solve it by using break
nums= (1,4,9,16,25,36,49,64,81,100,36,78)

X = 36

i = 0# intialization
while i < len(nums):
    if(nums[i] == X):
        print("found at idx", i)
        break
    else:
        print("finding...")
    i += 1


print ("end of loop")