# ==========================================
# RETROVERSE - Inventario de Productos Retro
# ==========================================

class RegProductoRetro:
    def __init__(
        self,
        codigo_producto,
        nombre_articulo,
        categoria,
        año_fabricacion,
        estado_conservacion,
        precio_ars,
        stock_disponible,
        requiere_subasta
    ):
        self.codigo_producto = codigo_producto
        self.nombre_articulo = nombre_articulo
        self.categoria = categoria
        self.año_fabricacion = año_fabricacion
        self.estado_conservacion = estado_conservacion
        self.precio_ars = precio_ars
        self.stock_disponible = stock_disponible
        self.requiere_subasta = requiere_subasta


# Lista que almacena los registros
inventario = []


def buscar_por_codigo(codigo):
    """Devuelve el producto si existe."""
    for producto in inventario:
        if producto.codigo_producto == codigo:
            return producto
    return None


while True:

    print("\n===== RETROVERSE =====")
    print("1. Cargar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto por código")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    # --------------------------------------
    # CARGAR PRODUCTO
    # --------------------------------------
    if opcion == "1":

        codigo = input("Código del producto: ")

        if buscar_por_codigo(codigo) is not None:
            print("ERROR: Ya existe un producto con ese código.")
            continue

        nombre = input("Nombre del artículo: ")
        categoria = input("Categoría: ")
        anio = int(input("Año de fabricación: "))
        estado = input("Estado de conservación: ")
        precio = float(input("Precio (ARS): "))
        stock = int(input("Stock disponible: "))

        respuesta = input(
            "¿Requiere subasta? (s/n): "
        ).lower()

        requiere_subasta = respuesta == "s"

        nuevo_producto = RegProductoRetro(
            codigo,
            nombre,
            categoria,
            anio,
            estado,
            precio,
            stock,
            requiere_subasta
        )

        inventario.append(nuevo_producto)

        print("Producto cargado correctamente.")

    # --------------------------------------
    # MOSTRAR PRODUCTOS
    # --------------------------------------
    elif opcion == "2":

        if len(inventario) == 0:
            print("No hay productos cargados.")
        else:

            print("\n===== INVENTARIO =====")

            for producto in inventario:
                print("---------------------------")
                print(f"Código: {producto.codigo_producto}")
                print(f"Nombre: {producto.nombre_articulo}")
                print(f"Categoría: {producto.categoria}")
                print(f"Año: {producto.año_fabricacion}")
                print(f"Estado: {producto.estado_conservacion}")
                print(f"Precio ARS: ${producto.precio_ars:.2f}")
                print(f"Stock: {producto.stock_disponible}")
                print(f"Requiere subasta: {producto.requiere_subasta}")

    # --------------------------------------
    # BUSCAR PRODUCTO
    # --------------------------------------
    elif opcion == "3":

        codigo = input("Ingrese el código a buscar: ")

        producto = buscar_por_codigo(codigo)

        if producto is None:
            print("Producto no encontrado.")
        else:
            print("\n===== PRODUCTO ENCONTRADO =====")
            print(f"Código: {producto.codigo_producto}")
            print(f"Nombre: {producto.nombre_articulo}")
            print(f"Categoría: {producto.categoria}")
            print(f"Año: {producto.año_fabricacion}")
            print(f"Estado: {producto.estado_conservacion}")
            print(f"Precio ARS: ${producto.precio_ars:.2f}")
            print(f"Stock: {producto.stock_disponible}")
            print(f"Requiere subasta: {producto.requiere_subasta}")

    # --------------------------------------
    # SALIR
    # --------------------------------------
    elif opcion == "4":
        print("Gracias por utilizar RetroVerse.")
        break

    else:
        print("Opción inválida.")