class Venta:
    def __init__(self, usuario_id: str, codigo_producto: str, cantidad: int):
        """
        Crea una nueva venta
        :param usuario_id: Identificación del usuario que compró
        :param codigo_producto: Código del producto vendido
        :param cantidad: Cantidad de unidades vendidas
        """
        self._usuario_id = usuario_id
        self._codigo_producto = codigo_producto
        self._cantidad = cantidad

    # ---------- Propiedades (solo lectura) ----------
    @property
    def usuario_id(self) -> str:
        return self._usuario_id

    @property
    def codigo_producto(self) -> str:
        return self._codigo_producto

    @property
    def cantidad(self) -> int:
        return self._cantidad

    # ---------- Convertir objeto → diccionario ----------
    def a_diccionario(self) -> dict:
        """Convierte la venta en un diccionario para guardarlo en JSON"""
        return {
            "usuario_id": self._usuario_id,
            "codigo_producto": self._codigo_producto,
            "cantidad": self._cantidad
        }

    # ---------- Crear objeto desde diccionario ----------
    @classmethod
    def desde_diccionario(cls, datos: dict):
        """Crea una venta a partir de los datos leídos de un archivo"""
        return cls(
            datos["usuario_id"],
            datos["codigo_producto"],
            datos["cantidad"]
        )