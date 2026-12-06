obat = {
    'nama_obat' : 'bodrek',
    'kode_obat' : 'A001',
    'harga' : 2000
}

print('loop pada key')

for k in obat:
    print(k)


print('loop pada key dan value')
for k,v in obat.items():
    print(f'{k} : {v}')

obat['harga'] = 10000

for k,v in obat.items():
    print(f'{v} : {k}')

