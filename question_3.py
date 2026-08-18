""" (Q)-WAP to check if a list contains a palindrome of elements.(hint:use copy() method)
   palindrome is basically ex-[1,2,3,2,1],[racecar],[1,2,1]."""
list1 =[1,2,1]
list2 =[1,2,3]
copy_list1 =list1.copy()
copy_list1.reverse()
if(copy_list1 == list1):
    print("palindrome")
else:
    print("not palindrome")
