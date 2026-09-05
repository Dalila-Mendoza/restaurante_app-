# Sistema de Gestión para Restaurante
Es un sistema básico de administración de un restaurante desarrollado en Python utilizando Programación Orientada a Objetos.

El proyecto permite administrar productos y usuarios mediante una arquitectura modular que separa los modelos, los servicios y el punto de entrada principal del programa.

En la Semana 9 se incorporaron las principales estructuras de datos de Python: listas, tuplas, diccionarios y conjuntos. Cada estructura cumple una función específica dentro del funcionamiento del sistema.

# Datos del estudiante
Dalila Yamilet Mendoza Bravo

Estructura del proyecto
restaurante_app/ ├── modelos/ │ ├── init.py │ ├── producto.py │ ├── usuario.py │ └── venta.py
├── datos/
│ ├── productos.json │ ├── usuarios.json
│ └── ventas.json
├── servicios/ │ ├── init.py │ ├── restaurante.py │ └── archivo_servicio.py ├── main.py └── README.md

# Responsabilidad de cada clase
Producto La clase Producto representa los productos disponibles en el restaurante.

Sus atributos principales son:

Código Nombre Categoría Precio Stock

Usuario La clase Usuario representa de forma general a las personas registradas en el sistema.

Sus atributos principales son:

Identificación Nombre Correo

Venta La clase Venta representa una transacción realizada por un usuario.

Sus atributos principales son:

Identificación del usuario que compró Código del producto vendido Cantidad de unidades adquiridas

Permite registrar el historial de compras y se almacena en formato JSON.

Restaurante La clase Restaurante pertenece a la capa de servicios y se encarga de administrar las colecciones de productos y usuarios.

Entre sus operaciones se encuentran:

Registrar productos. Buscar productos. Actualizar productos. Eliminar productos. Listar productos. Registrar usuarios. Listar usuarios. Obtener categorías únicas. Realizar venta
Consultar ventas por usuario

ArchivoServicio ArchivoServicio El servicio ArchivoServicio se encarga de la persistencia de productos, usuarios y ventas, permitiendo: Cargar productos, usuarios y ventas desde archivos JSON al iniciar la aplicación. Guardar automáticamente cada colección tras realizar cambios. Manejar excepciones específicas: FileNotFoundError, JSONDecodeError, PermissionError, KeyError y ValueError.

# Estructuras de datos utilizadas
Lista Se utilizan listas para almacenar los objetos Producto y Usuario.

self.productos: list[Producto] = [] self.usuarios: list[Usuario] = [] Las listas permiten agregar, eliminar, buscar y recorrer elementos de forma dinámica.

# Tupla
Se utiliza una tupla para almacenar las opciones principales del menú.

OPCIONES_MENU: tuple[str, ...] = ( "Registrar producto", "Buscar producto", "Actualizar producto", "Eliminar producto", "Listar productos", "Registrar usuario", "Listar usuarios", "Mostrar categorías", "Realizar venta",
"Consultar ventas", "Salir" ) La tupla es adecuada porque las opciones del menú permanecen estables durante la ejecución.

# Diccionario
Se utiliza un diccionario para relacionar cada número del menú con la función que debe ejecutarse.

acciones = { 1: registrar_producto, 2: buscar_producto, 3: actualizar_producto } Esto permite organizar la ejecución de las diferentes opciones del sistema.

# Conjunto
Se utiliza un conjunto para obtener las categorías únicas de los productos.

categorias = { producto.categoria for producto in self.productos } El conjunto evita que una misma categoría aparezca repetida.

# Validaciones
El sistema incorpora validaciones para:

Evitar códigos de productos duplicados. Evitar identificaciones de usuarios duplicadas. Evitar precios negativos. Controlar entradas numéricas incorrectas. Evitar que campos importantes de los usuarios queden vacíos. Controlar opciones inválidas del menú. Validar que exista stock suficiente antes de vender. Validar que la cantidad a vender sea mayor a cero. Verificar que el usuario y el producto existan antes de registrar la venta.

# Funcionamiento
El programa se ejecuta desde main.py.

El usuario selecciona una opción del menú y proporciona la información solicitada. main.py crea los objetos necesarios y utiliza los métodos de la clase Restaurante.

Las operaciones sobre las colecciones se mantienen dentro de la clase Restaurante, evitando que main.py modifique directamente las listas internas.

# Ejecución
Desde la carpeta principal del proyecto se ejecuta:

python main.py Luego aparecerá el menú:

======================================== SISTEMA DE RESTAURANTE
Registrar producto
Buscar producto
Actualizar producto
Eliminar producto
Listar productos
Registrar usuario
Listar usuarios
Mostrar categorías
Realizar venta
Consultar ventas
Salir
# Descripción de la mejora
Se amplió el sistema incorporando el módulo de ventas, permitiendo:

Registrar la venta de un producto a un usuario.
Validar que existan ambos registros y que haya stock suficiente.
Descontar automáticamente las unidades vendidas del inventario.
Consultar el historial de compras por identificación.
Extender la persistencia JSON a productos, usuarios y ventas.
Restaurante App - Semana 12
# Mejoras implementadas
Búsqueda de productos por código: se utiliza un diccionario como índice auxiliar productos_por_codigo para acceder directamente sin recorrer toda la lista.
Búsqueda de usuarios por identificación: se utiliza un diccionario usuarios_por_id como índice auxiliar.
Consulta de ventas por usuario: se agrupan las ventas en un diccionario ventas_por_usuario para obtenerlas de forma inmediata.
Colecciones utilizadas
Listas principales: _productos, _usuarios, _ventas → para almacenar, recorrer y persistir los objetos en JSON.
Diccionarios auxiliares (índices): productos_por_codigo, usuarios_por_id, ventas_por_usuario → exclusivamente para búsquedas rápidas.
Funcionamiento
Al iniciar el programa se cargan los datos desde JSON y se reconstruyen automáticamente los índices.
Al registrar nuevos datos se mantienen sincronizadas las listas y los índices.
Funcionamiento de las ventas
Al registrar una venta:

Se valida que la identificación del usuario y el código del producto existan.
Se comprueba que la cantidad sea mayor a cero y que el stock sea suficiente.
Se crea el registro de la venta y se reduce el stock del producto.
Se guardan automáticamente los archivos productos.json y ventas.json.
Carga al iniciar
Al ejecutar main.py, se crea el objeto Restaurante.
Se invoca la carga de productos, usuarios y ventas desde sus respectivos archivos JSON.
Cada registro se reconstruye como objeto correspondiente (Producto, Usuario, Venta).
Si algún archivo no existe o está dañado, se inicia con lista vacía sin detener el programa.
Guardado automático
Cada operación que modifique productos, usuarios o el inventario tras una venta actualiza de inmediato los archivos JSON correspondientes.

# Manejo de excepciones implementado
FileNotFoundError: El archivo no existe → se inicia con lista vacía. JSONDecodeError: El archivo existe pero tiene formato inválido → se notifica y se inicia con lista vacía. PermissionError: Sin permisos de lectura/escritura → se notifica al usuario. KeyError: Falta un campo obligatorio en un registro → se omite ese registro. ValueError: Datos con tipo incorrecto → se omite el registro afectado.

# Notas importantes
El archivo datos/productos.json se crea automáticamente al registrar el primer producto. No editar el archivo JSON manualmente mientras el programa está en ejecución, ya que los cambios se sobrescribirán. La persistencia se aplica únicamente a productos, tal como lo solicita la actividad. Los usuarios permanecen en memoria. Ahora también se crean y mantienen automáticamente usuarios.json y ventas.json. El stock de los productos se actualiza automáticamente al registrar una venta. Toda la información (productos, usuarios y ventas) se conserva al cerrar y volver a abrir el programa.

# Reflexión
La incorporación de las estructuras list, tuple, dict y set permitió mejorar la organización del sistema y administrar los datos de una manera más eficiente. Cada estructura fue utilizada para una necesidad concreta del restaurante, evitando emplearlas únicamente como ejemplos de sintaxis. Además, mantener la administración de las colecciones dentro de la clase Restaurante permite conservar una arquitectura modular y facilita futuras mejoras del proyecto.alidadciones