from random import randint

minimo=int(input("Limite Minimo"))
maximo=int(input("Limite Maximo"))

alea= randint(minimo,maximo)
print(f"aleatorio: {alea}")
print(f"El numero aleatorio generad es{alea}")
if alea %2==0:
    alea = alea + 1
    print(f"Por ser un numero par se generara 10 impares partiendo de {alea}")
else:
    print(f"por ser impar se genera desde {alea}")

print(f"los impares partiendo de {alea} son:")
print(f"{alea}{alea+2} {alea+4} {alea+6} {alea+8} {alea+10} {alea+12} {alea+14} {alea+16} {alea+18} ")