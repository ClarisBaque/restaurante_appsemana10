# Restaurante App - Semana 10

Proyecto con arquitectura por capas en Python con persistencia JSON.

## Responsabilidad de componentes
- `datos/productos.json`: Almacenamiento persistente en formato JSON.
- `modelos/producto.py`: Clase de dominio Producto.
- `modelos/usuario.py`: Clase de dominio Usuario.
- `servicios/archivo_servicio.py`: Manejo de lectura y escritura del archivo JSON.
- `servicios/restaurante.py`: Lógica de negocio y gestión de productos.
- `main.py`: Punto de entrada e interfaz de consola.

## Ejecución
```bash
python main.py