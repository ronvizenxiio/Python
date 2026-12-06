abjad = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','z','y','z','a']

chiper = 1
teks_asli = "jnsnk aj odag0"
teks_baru = ""

for k in teks_asli:
    if k in abjad:
        idx_asli = abjad.index(k)
        idx_baru = idx_asli + chiper
        k_baru = abjad[idx_baru % len(abjad)]
        teks_baru = teks_baru + k_baru
    else:
        teks_baru = teks_baru + k
print(teks_baru)