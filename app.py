import math

print("*** CÍRCULO ***")
radio = float(input("Ingresa el radio => "))

area = math.pi * (radio ** 2)
perimetro = 2 * math.pi * radio

print(f"Área = {area}")
print(f"Perímetro = {perimetro}")