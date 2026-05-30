n1 = float(input("Ingrese la primera nota: "))
n2 = float(input("Ingrese la segunda nota: "))
n3 = float(input("Ingrese la tercera nota: "))

def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3
promedio = calcular_promedio(n1, n2, n3)
print("El promedio es:", promedio)