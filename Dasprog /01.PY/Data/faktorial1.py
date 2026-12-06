# contoh sederhana dari fungsi faktorial
def faktorial(n):
    if n <= 1: #base case
        return 1
    else: n * faktorial(n-1) # recursive case