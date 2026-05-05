monto_pagar=0
print("bienvenido colegio *Republica de Chillan*")
print("""
      Indique concepto a pagar:
      1) Matricula Basica
      2) Matricula Media
      """)
op=int(input("Seleccione:"))
if op ==1:
    monto_pagar = 45000
elif op ==2:
    monto_pagar=67000
else:
    print("Opcion invalida")

op2 = input("Pagara Centro de Padres (S/N):").upper()
if op2 == "S":
    print("Se incluirá el cobro de centro de padres de $10.000 pesos")
    monto_pagar += 10000

op3 = input("Pagara Mensualidad (S/N):").upper()
if op3 == "S":
    cuantas = int(input("Indique mensualidades a pagar (1 a 12):"))
    if cuantas>=3 and cuantas<=5:
        mensualidad=cuantas*30000
        descuento=mensualidad*0.06
        print(f"Se aplicara un descuento de 6% ${descuento}")
    elif cuantas>=6 and cuantas<=12:
        mensualidad =  cuantas * 30000
        descuento = mensualidad * 0.1
        print(f"Se aplicara un descuento de 10% {descuento}")
    else:
        print("No hay descuento")
        mensualidad=cuantas*30000
    print(f"Total a pagar en mensualidades {mensualidad-descuento}")
monto_pagar+=mensualidad-descuento
print(f"Total:{monto_pagar}")