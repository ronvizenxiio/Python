#1! = 1                 =1
#2! = 2 x 1             =2
#3! = 3 x 2 x 1         =6
#4! = 4 X 3 X 2 X 1     =24
#5! = 5 x 4 x 3 x 2 x 1 =120


#n! = n (n-1)!

def faktorial(n):
    if n <= 1:
        return 1 # base case
    else:
        return n * faktorial (n-1) # recursive case
for i in range (6):
    print(faktorial(i), end =" ")