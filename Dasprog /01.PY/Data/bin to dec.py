def bin_to_dec(biner):
    if not biner: #base case, ga ada digit lagi
        return 0
    else:
        kiri = int(biner[0]) * (2 ** (len(biner) -1))
        sisi = bin_to_dec(biner[1:])
        return kiri + sisi
print(bin_to_dec("1000"))