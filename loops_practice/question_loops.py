"""print the element of the following list using a loop :
[1,4,9,25,36,49,_ _ _ _ _ _ _,100]"""
nums= [1,4,9,16,25,36,49,64,81,100]
heroes = ["ironman","superman","flash","diablo","luffy","Asta","Rimru","kaneki","itachi"]
print(nums[0])
print(nums[1])
print(nums[3])
#we can solve it by using loops 
i = 0 # here i is an index

while i < len(nums):# in this question ,len(nums)=10
   print(nums[i]) #nums[0],nums[1],nums[2],nums[3]_ _ _ _ _ _ ,nums[9]
   i += 1
#for heroes
idx = 0
while idx < len(heroes):
   print(heroes[idx])
   idx += 1 