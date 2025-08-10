
import datetime
mahasiswa1 = {
    "nama":"dimas nur",
    "nim": "02266006",
    "sks_lulus":3,
    "beasiswa":True,
    "lahir" :datetime.datetime(2004,8,5)
}

mahasiswa2 = {
    "nama":"ratna komalla",
    "nim": "32434242",
    "sks_lulus":3,
    "beasiswa":False,
    "lahir" :datetime.datetime (1995,4,20)
}


mahasiswa3 = {
    "nama":"andi",
    "nim": "0343434",
    "sks_lulus":3,
    "beasiswa":True,
    "lahir" :datetime.datetime(2001,3,4)
}

data_mahasiswa = { 
    "mah001": mahasiswa1,
    "mah002": mahasiswa2,
    "mah003": mahasiswa3
}

print(f"{"key":<6} {"nama":<17} {"sks":<5} {"beasiswa":<9} {"lahir":<10}")
print("_"*50)

for mahasiswa in data_mahasiswa:
    key = mahasiswa

    nama = data_mahasiswa[key]["nama"]
    nim = data_mahasiswa[key]["nim"]
    sks = data_mahasiswa[key]["sks_lulus"]
    beasiswa = data_mahasiswa[key]["beasiswa"]
    lahir = data_mahasiswa[key]["lahir"].strftime("%x")

    print(f"{key:<6} {nama:<17} {sks:<5} {beasiswa:<9} {lahir:<10}")
