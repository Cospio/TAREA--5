def agregar_contacto(contactos):
    nombre = input("Ingrese el nombre: ")
    telefono = input("Ingrese el teléfono: ")
    correo = input("Ingrese el correo: ")

    contacto = {
        "nombre": nombre,
        "telefono": telefono,
        "correo": correo
    }

    contactos.append(contacto)
    print("Contacto agregado correctamente.")


def mostrar_contactos(contactos):
    if len(contactos) == 0:
        print("No hay contactos registrados.")
    else:
        print("\n--- LISTA DE CONTACTOS ---")
        for contacto in contactos:
            print(f"Nombre: {contacto['nombre']}")
            print(f"Teléfono: {contacto['telefono']}")
            print(f"Correo: {contacto['correo']}")
            print("-" * 30)


def buscar_contacto(contactos):
    nombre_buscar = input("Ingrese el nombre a buscar: ")

    encontrado = False

    for contacto in contactos:
        if contacto["nombre"].lower() == nombre_buscar.lower():
            print("\nContacto encontrado:")
            print(f"Nombre: {contacto['nombre']}")
            print(f"Teléfono: {contacto['telefono']}")
            print(f"Correo: {contacto['correo']}")
            encontrado = True
            break

    if not encontrado:
        print("Contacto no encontrado.")


def menu():
    contactos = []

    while True:
        print("\n AGENDA DE CONTACTOS ")
        print("1. Agregar contacto")
        print("2. Mostrar contactos")
        print("3. Buscar contacto")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_contacto(contactos)
        elif opcion == "2":
            mostrar_contactos(contactos)
        elif opcion == "3":
            buscar_contacto(contactos)
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")


menu()