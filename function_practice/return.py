    #average of 3 numbers

def calc_avg(a, b, c):
     sum = a + b + c
     avg = sum / 3
     return avg

 
s = calc_avg(1, 2, 3)
print(s)
print(s)

   # OR(without using return)
def calc_avg(a, b, c):
     sum = a + b + c
     avg = sum / 3
     print(avg)

 
calc_avg(10, 20, 30)

calc_avg(50, 40, 60)