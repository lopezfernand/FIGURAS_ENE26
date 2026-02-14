print("*** TRIÁNGULO ***")

base = float(input("Ingresa la base => "))
altura = float(input("Ingresa la altura => "))

lado1 = float(input("Ingresa el lado 1 => "))
lado2 = float(input("Ingresa el lado 2 => "))
lado3 = float(input("Ingresa el lado 3 => "))

area = (base * altura) / 2
perimetro = lado1 + lado2 + lado3

print(f"Área = {area}")
print(f"Perímetro = {perimetro}")