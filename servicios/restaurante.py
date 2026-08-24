import json
import os

# Definición directa para evitar fallos de rutas
class Producto:
    def __init__(self, id_producto, nombre, precio):
        self.id = id_producto
        self.nombre = nombre
        self.precio = precio

    def a_diccionario(self):
        return {"id": self.id, "nombre": self.nombre, "precio": self.precio}

    @staticmethod
    def desde_diccionario(datos):
        return Producto(datos["id"], datos["nombre"], datos["precio"])


class ArchivoServicio:
    def __init__(self, ruta_archivo="datos/productos.json"):
        self.ruta = ruta_archivo

    def guardar_datos(self, datos):
        try:
            os.makedirs(os.path.dirname(self.ruta), exist_ok=True)
            with open(self.ruta, 'w', encoding='utf-8') as f:
                json.dump(datos, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error al guardar: {e}")

    def cargar_datos(self):
        if not os.path.exists(self.ruta):
            return []
        try:
            with open(self.ruta, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []


class Restaurante:
    def __init__(self):
        self.archivo_servicio = ArchivoServicio()
        self.productos = []
        self.cargar_productos()

    def cargar_productos(self):
        datos = self.archivo_servicio.cargar_datos()
        self.productos = [Producto.desde_diccionario(p) for p in datos]

    def guardar_productos(self):
        datos = [p.a_diccionario() for p in self.productos]
        self.archivo_servicio.guardar_datos(datos)

    def listar_productos(self):
        if not self.productos:
            print("\n No hay productos registrados.")
            return
        print("\n--- LISTA DE PRODUCTOS ---")
        for p in self.productos:
            print(f"ID: {p.id} | Nombre: {p.nombre} | Precio: ${p.precio:.2f}")

    def agregar_producto(self, id_prod, nombre, precio):
        nuevo = Producto(id_prod, nombre, precio)
        self.productos.append(nuevo)
        self.guardar_productos()
        print(f"\n Producto '{nombre}' guardado con éxito.")