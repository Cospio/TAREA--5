nombre = input("Ingrese el nombre del estudiante: ")
edad = int(input("Ingrese la edad del estudiante: "))
ciudad = input("Ingrese la ciudad del estudiante: ")

def crear_estudiante(nombre, edad, ciudad):
    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "ciudad": ciudad
    }
    return estudiante

datos = crear_estudiante(nombre, edad, ciudad)

print("Diccionario completo:")
print(datos)
print("\nNombre del estudiante:", datos["nombre"])
