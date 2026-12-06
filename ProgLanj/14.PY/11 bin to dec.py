def bin_to_dec(binner):
    if not binner :
        return 0
    else:
        paling_kiri = int(binner[0]) * (2 ** (len(binner) - 1))
        sisanya = bin_to_dec(binner[1:])
        return paling_kiri + sisanya
    
print(bin_to_dec("11011"))