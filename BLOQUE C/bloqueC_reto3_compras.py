def agregar_producto(lista):
    producto = input("Ingrese el producto: ")
    lista.append(producto)
    print("Producto agregado.")

def mostrar_productos(lista):
    if len(lista) == 0:
        print("La lista está vacía.")
    else:
        print("\nLista de productos:")
        for i, producto in enumerate(lista, start=1):
            print(f"{i}. {producto}")

def eliminar_producto(lista):
    producto = input("Ingrese el producto a eliminar: ")

    if producto in lista:
        lista.remove(producto)
        print("Producto eliminado.")
    else:
        print("Producto no encontrado.")

def principal():
    productos = []

    while True:
        print("\n MENÚ ")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Eliminar producto")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto(productos)
        elif opcion == "2":
            mostrar_productos(productos)
        elif opcion == "3":
            eliminar_producto(productos)
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")

principal()