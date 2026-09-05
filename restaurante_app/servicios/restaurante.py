from modelos import Producto, Usuario, Venta


class RestauranteServicio:
    def __init__(self, archivo_servicio):
        self.archivo = archivo_servicio
        self._productos = self.archivo.cargar_productos()
        self._usuarios = self.archivo.cargar_usuarios()
        self._ventas = self.archivo.cargar_ventas()

        self.productos_por_codigo = {}
        self.usuarios_por_id = {}
        self.ventas_por_usuario = {}

        self._reconstruir_indices()

    def _reconstruir_indices(self):
        # Índice de productos por código
        self.productos_por_codigo = {p.codigo: p for p in self._productos}

        # Índice de usuarios por identificación
        self.usuarios_por_id = {u.identificacion: u for u in self._usuarios}

        # Índice de ventas agrupadas por usuario
        self.ventas_por_usuario.clear()
        for venta in self._ventas:
            id_usuario = venta.usuario_id
            if id_usuario not in self.ventas_por_usuario:
                self.ventas_por_usuario[id_usuario] = []
            self.ventas_por_usuario[id_usuario].append(venta)

    # ---------- BÚSQUEDAS ----------
    def buscar_usuario(self, identificacion):
        return self.usuarios_por_id.get(identificacion)

    def buscar_producto(self, codigo):
        return self.productos_por_codigo.get(codigo)
    # ---------- PRODUCTOS ----------
    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            return False
        self._productos.append(producto)
        self.productos_por_codigo[producto.codigo] = producto
        self._guardar_todo()
        return True

    def actualizar_producto(self, codigo, nombre, categoria, precio) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False

        nuevo_producto = Producto(codigo, nombre, categoria, precio, producto.stock)
        indice = self._productos.index(producto)
        self._productos[indice] = nuevo_producto

        self._guardar_todo()
        return True

    def eliminar_producto(self, codigo) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        self._productos.remove(producto)
        self._guardar_todo()
        return True

    def listar_productos(self):
        return self._productos

    def obtener_categorias(self):
        return {p.categoria for p in self._productos}

    # ---------- USUARIOS ----------
    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False
        self._usuarios.append(usuario)
        self.usuarios_por_id[usuario.identificacion] = usuario
        self._guardar_todo()
        return True

    def listar_usuarios(self):
        return self._usuarios

    # ---------- VENTAS ----------
    def vender_producto(self, codigo_producto, identificacion_usuario, cantidad):
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None or producto is None:
            return False
        if cantidad <= 0 or producto.stock < cantidad:
            return False

        venta = Venta(identificacion_usuario, codigo_producto, cantidad)
        self._ventas.append(venta)
        uid = venta.usuario_id
        if uid not in self.ventas_por_usuario:
         self.ventas_por_usuario[uid] = []
         self.ventas_por_usuario[uid].append(venta)
        producto.vender(cantidad)

        self._guardar_todo()
        return True

    def consultar_ventas_usuario(self, identificacion_usuario):
        return self.ventas_por_usuario.get(identificacion_usuario, [])

    def _guardar_todo(self):
        self.archivo.guardar_productos(self._productos)
        self.archivo.guardar_usuarios(self._usuarios)
        self.archivo.guardar_ventas(self._ventas)