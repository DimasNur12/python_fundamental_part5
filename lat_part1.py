# fromkeys
import datetime
import os
import string
import random

# template 
mahasiswa_template = {
    "nama":"nama",
    "nim": "000000",
    "sks_lulus":0,
    "lahir" :datetime.datetime(1111,1,1)
}

data_mahaiswa = {}

while True:
    os.system("cls") #untuk windows
    print(f"{'SELAMAT DATANG':^20}")
    print(f"{'DATA MAHASISWA':^20}")
    print("-"*20)

    mahasiswa = dict.fromkeys(mahasiswa_template.keys())
    mahasiswa['nama'] = input("nama mahasiswa: ")
    mahasiswa['nim'] = input("nim mahasiswa: ")
    mahasiswa['sks_lulus'] = int(input("SKS lulus: "))
    TAHUN_LAHIR = int(input("tahun lahir (yyy): "))
    BULAN_LAHIR = int(input("bulan lahir(1-12): "))
    TANGGAL_LAHIR = int(input("tanggal lahir: "))
    mahasiswa['lahir'] = datetime.datetime(TAHUN_LAHIR,BULAN_LAHIR,TANGGAL_LAHIR)
    

    key = ''.join((random.choice(string.ascii_uppercase) for i in range(6)))
    data_mahaiswa.update({key:mahasiswa})
    print(f"\n{"key":<6} {"nama":<17} {"sks":<5} {"nim":<10} {"lahir":<10}")
    print("_"*50)

    for mahasiswa in data_mahaiswa:
        key = mahasiswa
        
        nama = data_mahaiswa[key]['nama']
        nim = data_mahaiswa[key]['nim']
        sks = data_mahaiswa[key]['sks_lulus']
        lahir = data_mahaiswa[key]['lahir'].strftime("&%")

        print(f"{key:<6} {"nama":<17} {nim:<8} {sks:<5} {lahir:<10}")

    print("\n")

    is_done = input("mauu lanjut broo (y/n)? ")
    if is_done == "n":
        break