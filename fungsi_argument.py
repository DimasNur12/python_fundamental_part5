''' fungsi dengan arghument (input)'''
import os
import copy
# def nama_fungsi(argument):
os.system("cls")
def hello_world(nama) :
    ''' fungsi hello world menerima input dengan variable nama'''
    print(f"selamat datang dunai wahai {nama}")

hello_world("dimas")
# program tembah

def tambah(angka_1, angka_2):
    '''fungsi tambah'''
    hasil = angka_1 + angka_2
    print(f"{angka_1} + {angka_2} = {hasil}")

tambah(3,7)
tambah(1000,1)

def say_hay(list_peserta):
    data_peserta = list_peserta.copy()
    for peserta in data_peserta:
        print(f"yang terhormat {peserta}")
anggota_boyband = {"dimas","ratna","dudung","kuy"}

say_hay(anggota_boyband)