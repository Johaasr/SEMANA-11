from servicios.inventario import Inventario
from modelo.producto import Producto

def menu():
    inventario = Inventario()

    while True:
        print("""
SISTEMA DE INVENTARIO ACTUALIZADO
1. Añadir producto
2. Eliminar producto
3. Actualizar producto
4. Buscar por nombre
5. Mostrar todos
6. Guardar y salir
""")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_producto = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))

            producto = Producto(id_producto, nombre, cantidad, precio)
            inventario.añadir_producto(producto)

        elif opcion == "2":
            id_producto = input("ID: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            id_producto = input("ID: ")
            cantidad = int(input("Nueva cantidad: "))
            precio = float(input("Nuevo precio: "))
            inventario.actualizar_producto(id_producto, cantidad, precio)

        elif opcion == "4":
            nombre = input("Nombre: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            inventario.guardar_archivo()
            print("Guardado correctamente.")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()