'''*args'''

def fungsi(nama,tinggi,berat):
    print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

fungsi("dimas",170,50)

def fungsi(data_list):
    data = data_list.copy()
    nama = data[0]
    tinggi = data[1]
    berat = data[2]
    print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

fungsi(["ratna",100,120])

# kenalan dengan *args

def fungsi(*args):
    nama = args[0]
    tinggi = args[1]
    berat = args [2]
    print(f"{nama} punya tinggi {tinggi} dan berat {berat}")

fungsi("deva",160,45)

# studi kasus
def tambah(*data):
    output = 0
    for angka in data:
        output+= angka

    return output

hasil = tambah(1,2,3,4,5,6,7,8) # penjumlahhan
print(f"hasil = {hasil}")

hasil = tambah(3,5,7,9,11,17,19,21)
print(f"hasil = {hasil}")

