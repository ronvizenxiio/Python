# cth recusive binary
# dec(n/2) + str(n%2)
def dec_to_bin(n):
    if n == 0:
        return "0"
    else: 
        return dec_to_bin(n/2) + str(n%2)
for i in range(10):
    print(dec_to_bin(i), end="")
print()