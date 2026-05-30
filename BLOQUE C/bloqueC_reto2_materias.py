def calcular_promedio(notas):
    return sum(notas) / len(notas)

def mostrar_resultado(materia, promedio):
    if promedio >= 7:
        estado = "Aprobada"
    else:
        estado = "Reprobada"

    print(f"{materia}: Promedio = {promedio:.2f} -> {estado}")

def principal():
    materias = []
    promedios = []

    for i in range(3):
        materia = input(f"\nIngrese la materia {i + 1}: ")
        materias.append(materia)

        notas = []

        for j in range(3):
            nota = float(input(f"Ingrese la calificación {j + 1} de {materia}: "))
            notas.append(nota)

        promedio = calcular_promedio(notas)
        promedios.append(promedio)

    print("\n RESULTADOS ")

    for i in range(3):
        mostrar_resultado(materias[i], promedios[i])

principal()