def llenar_frutas():
    frutas = []
    while True:
        fruta = input("Ingresa una fruta (o escribe 'salir' para terminar): ")
        if fruta.lower() == "salir":
            break
        frutas.append(fruta)
    return frutas

lista_frutas = llenar_frutas()
print("Lista final:", lista_frutas)