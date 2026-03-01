import json
import os
from modelo.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = {}  # Diccionario {id: Producto}
        self.archivo = "datos/inventario.json"
        self.cargar_archivo()
    # CRUD

    def añadir_producto(self, producto):
        if producto.get_id() in self.productos:
            print("ID ya existe.")
        else:
            self.productos[producto.get_id()] = producto
            print("Producto agregado.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("Producto eliminado.")
        else:
            print("No encontrado.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            if cantidad is not None:
                self.productos[id_producto].set_cantidad(cantidad)
            if precio is not None:
                self.productos[id_producto].set_precio(precio)
            print("Actualizado.")
        else:
            print("No encontrado.")

    def buscar_por_nombre(self, nombre):
        resultados = [
            p for p in self.productos.values()
            if nombre.lower() in p.get_nombre().lower()
        ]

        if resultados:
            for p in resultados:
                self.mostrar_producto(p)
        else:
            print("Sin resultados.")

    def mostrar_todos(self):
        if not self.productos:
            print("Inventario vacío.")
        else:
            for p in self.productos.values():
                self.mostrar_producto(p)

    def mostrar_producto(self, producto):
        print(f"""
ID: {producto.get_id()}
Nombre: {producto.get_nombre()}
Cantidad: {producto.get_cantidad()}
Precio: ${producto.get_precio():.2f}
-------------------------
""")

    # ARCHIVOS JSON

    def guardar_archivo(self):
        os.makedirs("datos", exist_ok=True)

        with open(self.archivo, "w") as f:
            json.dump(
                [p.to_dict() for p in self.productos.values()],
                f,
                indent=4
            )

    def cargar_archivo(self):
        try:
            with open(self.archivo, "r") as f:
                datos = json.load(f)
                for item in datos:
                    producto = Producto.from_dict(item)
                    self.productos[producto.get_id()] = producto
        except FileNotFoundError:
            print("Archivo nuevo será creado.")