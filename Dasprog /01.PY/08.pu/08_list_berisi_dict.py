matkul = [
    {
        'nama_matkul' : 'Dasar pemrogrman',
        'kode_matkul' : 'A001',
        'SKS' : 3
    },
    {
        'nama_matkul' : 'Basis data',
        'kode_matkul' : 'A002',
        'SKS' : 3
    },
    {
        'nama_matkul' : 'Komputer grafis',
        'kode_matkul' : 'A003',
        'SKS' : 2
    },
    {
        'nama_matkul' : 'Perancangan sistem',
        'kode_matkul' : 'A004',
        'SKS' : 3
    },
    {
        'nama_matkul' : 'Aljabar linier',
        'kode_matkul' : 'A005',
        'SKS' : 3
    },
    {
        'nama_matkul' : 'Manajemin finansial',
        'kode_matkul' : 'A006',
        'SKS' : 2
    },
    {
        'nama_matkul' : 'Pemrograman lanjut',
        'kode_matkul' : 'A007',
        'SKS' : 3
    }
]

for matkul in matkul:
    print(f'mata kuliah {matkul['nama_matkul']} dengan kode {matkul['kode_matkul']} memiliki sks sebesar {matkul['SKS']} sks')