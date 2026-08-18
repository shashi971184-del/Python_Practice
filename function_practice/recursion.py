## when a function calls itself repeatedly.
 # recursion are interelated with loops (jo kaam recursion se ho skta hai oo loops se ve ho sakta hai)

     # Recursive function
def show(n):
      if(n == 0): #base case (jo decide krta hai recursion kb rukega)
         return
      print(n)
      show(n-1)

show(5)   