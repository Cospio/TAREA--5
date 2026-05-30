nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def evaluar_promedio(promedio):
    if promedio >= 7:
        return "Aprobado"
    else:
        return "Reprobado"

promedio = calcular_promedio(nota1, nota2, nota3)

resultado = evaluar_promedio(promedio)

print("Promedio:", promedio)
print("Resultado:", resultado)