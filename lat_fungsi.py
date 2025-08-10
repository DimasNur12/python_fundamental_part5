'''latihan fungsi'''

import os

# menghitung luas dan keliling persegi panjang

# membuat header program
def header():
    '''fungsi heder'''
    os.system("cls")
    print(f"{'MENGHITUNG LUAS':^30}")
    print(f"{'MENGHITUNG PERSEGI PANJANG':^30}")
    print(f"{'-'*40:^30}")

# mengambil input user
def input_user():
    '''funsgi input user'''
    lebar = int(input("masukan nilai lebar: "))
    panjang = int(input("masukan nilai panjang: "))
    return lebar,panjang

# menhitung luas
def hitung_luas(lebar,panjang):
    '''fungsi luas'''
    return lebar*panjang

# keliling
def hitung_keliling(lebar,panjang):
    '''keliling'''
    return 2*(lebar+panjang)

def dispaly(message,value):
    print(f"hasil perhitunngan {message} = {value}")

# program utama
while True:
    header()
    LEBAR,PANJANG =input_user()
    LUAS = hitung_luas(LEBAR,PANJANG)
    KELILING = hitung_keliling(LEBAR,PANJANG)

    dispaly("luas",LUAS)
    dispaly("keliling",KELILING)

    isContinue = input("apakah lanjut (y?n)? ")
    if isContinue == "n":
        break
print("PROGRAM SELESAI, TERiMA GAJI!!")



