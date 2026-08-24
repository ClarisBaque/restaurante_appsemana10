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