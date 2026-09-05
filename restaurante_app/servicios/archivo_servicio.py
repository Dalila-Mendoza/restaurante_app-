import json
from modelos import Producto, Usuario, Venta

class ArchivoServicio:
    # ---------- CARGA DE ARCHIVOS ----------
    def cargar_productos(self):
        try:
            with open("datos/productos.json", "r", encoding="utf-8") as f:
                datos = json.load(f)
            return [Producto.desde_diccionario(item) for item in datos]
        except FileNotFoundError:
            return []

    def cargar_usuarios(self):
        try:
            with open("datos/usuarios.json", "r", encoding="utf-8") as f:
                datos = json.load(f)
            return [Usuario.desde_diccionario(item) for item in datos]
        except FileNotFoundError:
            return []

    # ==== NUEVO: Cargar ventas ====
    def cargar_ventas(self):
        try:
            with open("datos/ventas.json", "r", encoding="utf-8") as f:
                datos = json.load(f)
            return [Venta.desde_diccionario(item) for item in datos]
        except FileNotFoundError:
            return []

    # ---------- GUARDADO DE ARCHIVOS ----------
    def guardar_productos(self, productos):
        datos = [p.a_diccionario() for p in productos]
        with open("datos/productos.json", "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4)

    def guardar_usuarios(self, usuarios):
        datos = [u.a_diccionario() for u in usuarios]
        with open("datos/usuarios.json", "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4)

    #  ==== NUEVO: Guardar ventas ====
    def guardar_ventas(self, ventas):
        datos = [v.a_diccionario() for v in ventas]
        with open("datos/ventas.json", "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4)