daftar_mahasiswa = {
    "Muh. Arfin Nasri" : {
        "nim" : "240601036",
        "usia" : 19,
        "tahun_masuk" : 2024
    },
     "muhammad sultonulhakim" : {
        "nim" : "240601024",
        "usia" : 19,
        "tahun_masuk" : 2024
    },
    "roni samudra":{
        "nim" : "240601025",
        "usia" : 19,
        "tahun_masuk" : 2024
    },
    "julian ali hidayat" : {
        "nim" : "240601055",
        "usia" : 19,
        "tahun_masuk" : 2024
    }

}

for k,v in daftar_mahasiswa.items():
    print(f"{k} memiliki nim {v["nim"]} dan berusia {v["usia"]} tahun dan masuk pada tahun {v["tahun_masuk"]}")


obat = {
    "Bodrek" : {
        "harga" : 2000,
        "jenis" : "fill"
    },
    "parasetamol" : {
        "harga" : 5000,
        "jenis" : "pill"
    },
    "Promag" : {
        "harga" : 7000,
        "jenis" : "sirup"
    }
}

for key,value in obat.items():
    print(f"{key} memiliki harga {value["harga"]} dan berjenis {value["jenis"]}")
