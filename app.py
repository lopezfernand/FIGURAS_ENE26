def leer_numero(mensaje):
    while True:
        valor = input(mensaje)
        try:
            return float(valor)
        except ValueError:
            print("*** Error: ingresa solo números ***")

print("*** RECTÁNGULO ***")

base = leer_numero("Ingresa la base => ")
altura = leer_numero("Ingresa la altura => ")

area = base * altura
perimetro = 2 * (base + altura)

print(f"Área = {area}")
print(f"Perímetro = {perimetro}")