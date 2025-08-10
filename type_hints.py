''' type hints untuk fungdi '''
'''
studu kasus
def fungsi(parameter):
    hasil =  parameter**2
    print(hasil)
fungsi(1x)
fungsi("ucup")
fungsi(true)
'''


import string
def sepuluh_pangkat(argument:int) -> int:
    '''fungsi dengan hits'''
    output = 10**argument
    return output

HASIL = sepuluh_pangkat(4)
print(HASIL)

def display(argument:string):
    print(argument)

display("dimas")