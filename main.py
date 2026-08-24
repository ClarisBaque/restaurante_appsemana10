import sys
import os

# Agrega la ruta principal para garantizar que reconozca todas las carpetas
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from servicios.restaurante import Restaurante

def menu():
    restaurante = Restaurante()
    while True:
        print("\n=== RESTAURANTE APP (SEMANA 10) ===")
        print("1. Listar Productos")
        print("2. Agregar Producto")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            restaurante.listar_productos()
        elif opcion == "2":
            try:
                id_p = int(input("ID: "))
                nom = input("Nombre: ")
                pre = float(input("Precio: "))
                restaurante.agregar_producto(id_p, nom, pre)
            except ValueError:
                print("Datos inválidos.")
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()