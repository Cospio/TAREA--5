def registrar_producto(inventario):
    nombre = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio: "))
    stock = int(input("Ingrese el stock: "))

    producto = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }

    inventario.append(producto)
    print("Producto registrado correctamente.")


def mostrar_productos(inventario):
    if len(inventario) == 0:
        print("No hay productos registrados.")
    else:
        print("\n--- INVENTARIO ---")
        for producto in inventario:
            print(f"Nombre: {producto['nombre']}")
            print(f"Precio: ${producto['precio']:.2f}")
            print(f"Stock: {producto['stock']}")
            print("-" * 25)


def actualizar_stock(inventario):
    nombre = input("Ingrese el nombre del producto: ")

    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            nuevo_stock = int(input("Ingrese el nuevo stock: "))
            producto["stock"] = nuevo_stock
            print("Stock actualizado correctamente.")
            return

    print("Producto no encontrado.")


def eliminar_producto(inventario):
    nombre = input("Ingrese el nombre del producto a eliminar: ")

    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            inventario.remove(producto)
            print("Producto eliminado correctamente.")
            return

    print("Producto no encontrado.")


def menu():
    inventario = []

    while True:
        print("\n SISTEMA DE INVENTARIO ")
        print("1. Registrar producto")
        print("2. Mostrar productos")
        print("3. Actualizar stock")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(inventario)

        elif opcion == "2":
            mostrar_productos(inventario)

        elif opcion == "3":
            actualizar_stock(inventario)

        elif opcion == "4":
            eliminar_producto(inventario)

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción no válida.")


menu()