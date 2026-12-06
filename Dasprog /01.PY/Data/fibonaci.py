'''
1 1 2 3 5 8 13 21 34

f(n) = f(n-1)+ f(n-2)

'''
def fibonaci(n):
    if n <= 1:
        return 1
    else:
        return fibonaci(n-1) + fibonaci(n-2)

for i in range(8): # print(fibonaci(8))
    print(fibonaci(i),end="")