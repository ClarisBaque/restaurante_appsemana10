import json
import os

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