print("""
Concepto            Rango            Valor
Matrícula básica    1ro a 8vo        $45.000
Matrícula media     1ro a 4to        $67.000
Centro de padres    Todos los cursos $10.000
Mensualidad         Todos los cursos $30.000
""")

print("Bienvenido a colegio Republica de Chillan")

# Valores base
precio_basica = 45000
precio_media = 67000
precio_centro = 0
precio_mensualidad = 30000

# Selección matrícula
matricula = int(input("""Indique concepto a pagar:
1) Matricula Básica
2) Matricula Media
Seleccione: """))

if matricula == 1:
    total_matricula = precio_basica
elif matricula == 2:
    total_matricula = precio_media
else:
    print("Opción inválida")
    total_matricula = 0

# Centro de padres
c_padre = input("Pagara centro de padres? (S/N): ").upper()
if c_padre == "S":
    precio_centro = 10000
    print("Se incluira el cobro de centro de padres de $10.000")

# Mensualidades
total_mensualidades = 0
descuento = 0

mensualidad = input("Pagara Mensualidades? (S/N): ").upper()
if mensualidad == "S":
    cuotas = int(input("Indique numero de mensualidades a pagar (1 a 12): "))
    
    total_mensualidades = cuotas * precio_mensualidad

    # Descuentos
    if 3 <= cuotas <= 5:
        descuento = total_mensualidades * 0.06
    elif 6 <= cuotas <= 12:
        descuento = total_mensualidades * 0.10

# Total sin descuento
subtotal = total_matricula + precio_centro + total_mensualidades

# Descuento especial 20%
if (c_padre == "S") and (mensualidad == "S") and (cuotas == 12):
    descuento = subtotal * 0.20
    print(f"Se aplicará un descuento especial del 20%: ${int(descuento)}")
else:
    if descuento > 0:
        print(f"Se aplicará un descuento: ${int(descuento)}")

# Total final
total = subtotal - descuento

print(f"Total en matrícula: ${total_matricula + precio_centro}")
print(f"Total a pagar: ${int(total)}")