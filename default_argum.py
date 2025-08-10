'''Default argument'''

# conoth 1
def say_hello(nama = "kaysepp"):
    '''fungsi dengan default arument'''
    print(f"hallo {nama}")


say_hello("dimas")
say_hello()

#conoth 2
def sapa_dia(nama, pesan = "apa kabar?"):
    '''fungsi dengan satu input biasa, dan satu default'''
    print(f"haii {nama}, {pesan}")

sapa_dia("otong","haiii gangtengg")
sapa_dia("ucop")

# contoh 3
def hitung_pangkat(angka,pangkat):
    hasil = angka**pangkat
    return hasil

print(hitung_pangkat(2,4))

hasil = hitung_pangkat(pangkat=3,angka=5)
print(hasil)

# conoth 4
def fungsi(input1=1,input2=2,input3=3,input4=4):
    hasil = input1 + input2 + input3  + input4
    return hasil
print(fungsi())
print(fungsi(input3=10))