from random import randint

minimo=int(input("Indique limite Minino:"))
maximo=int(input("Indique limite Maximo:"))
aleatorio= randint (minimo,maximo)

if aleatorio % 2 != 0:
    #Como en impar
    aleatorio= aleatorio -1

print(f"{aleatorio}x1={aleatorio*1}")
print(f"{aleatorio}x2={aleatorio*2}")
print(f"{aleatorio}x3={aleatorio*3}")
print(f"{aleatorio}x4={aleatorio*4}")
print(f"{aleatorio}x5={aleatorio*5}")
print(f"{aleatorio}x6={aleatorio*6}")
print(f"{aleatorio}x7={aleatorio*7}")
print(f"{aleatorio}x8={aleatorio*8}")
print(f"{aleatorio}x9={aleatorio*9}")
print(f"{aleatorio}x10={aleatorio*10}")
print(f"{aleatorio}x11={aleatorio*11}")
print(f"{aleatorio}x12={aleatorio*12}")