''' fungsi dengan kembalian'''

# tempalte fungsi dengan kemabalian
# def nama_fungsi(argument):
#           badan fungsi
#           output
# fungsi kuadrat

print("-"*20)
print("kuadrat")
print("-"*20)
def kuadrat(input_angka):
    '''fungsi kuadrat'''
    output_kuadrat = input_angka**2
    return output_kuadrat

y = kuadrat(8)
print(y)

print(kuadrat(5))

z = 10 + kuadrat(6)
print(z)

# fungsi tambah 
print("-"*20)
print("pertambahanan")
print("-"*20)
def tambah(angka_1,angka_2):
    return angka_1 + angka_2
a = tambah(10,8)
print(a)

# fungsi depan return banyak
print("-"*20)
print("operasi matematika")
print("-"*20)
def operasi_matemaika(angka_1,angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2

    return tambah,kurang,kali,bagi
k,l,m,n = operasi_matemaika(10,5)

print(f"hasil tambah = {k}")
print(f"hasil kurang = {l}")
print(f"hasil kali = {m}")
print(f"hasil bagi = {n}")