from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante

OPCIONES_MENU: tuple[tuple[str, str], ...] = (
    ("1", "Registrar producto"),
    ("2", "Buscar producto"),
    ("3", "Actualizar producto"),
    ("4", "Eliminar producto"),
    ("5", "Listar productos"),
    ("6", "Registrar usuario"),
    ("7", "Listar usuarios"),
    ("8", "Mostrar categorías"),
    ("9", "Salir"),
)

SEPARADOR_DOBLE = "=" * 40
SEPARADOR_SIMPLE = "-" * 40


def solicitar_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def solicitar_precio(mensaje: str) -> float:
    while True:
        entrada = input(mensaje).strip()
        try:
            return float(entrada)
        except ValueError:
            print("Ingrese un valor numérico válido para el precio.\n")


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- Registrar producto ---")
    try:
        codigo = solicitar_texto("Código: ")
        nombre = solicitar_texto("Nombre: ")
        categoria = solicitar_texto("Categoría: ")
        precio = solicitar_precio("Precio: ")
        producto = Producto(codigo, nombre, categoria, precio)
    except ValueError as error:
        print(f"No se pudo registrar el producto: {error}")
        return

    if restaurante.registrar_producto(producto):
        print(f"Producto '{producto.nombre}' registrado correctamente.")
    else:
        print(f"Ya existe un producto con el código '{producto.codigo}'.")


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n--- Buscar producto ---")
    codigo = solicitar_texto("Código a buscar: ")
    producto = restaurante.buscar_producto(codigo)
    if producto is None:
        print(f"No se encontró ningún producto con el código '{codigo}'.")
        return
    print(producto)


def actualizar_producto(restaurante: Restaurante) -> None:
    print("\n--- Actualizar producto ---")
    codigo = solicitar_texto("Código del producto a actualizar: ")
    if restaurante.buscar_producto(codigo) is None:
        print(f"No se encontró ningún producto con el código '{codigo}'.")
        return

    try:
        nuevo_nombre = solicitar_texto("Nuevo nombre: ")
        nueva_categoria = solicitar_texto("Nueva categoría: ")
        nuevo_precio = solicitar_precio("Nuevo precio: ")
        actualizado = restaurante.actualizar_producto(
            codigo, nuevo_nombre, nueva_categoria, nuevo_precio
        )
    except ValueError as error:
        print(f"No se pudo actualizar el producto: {error}")
        return

    if actualizado:
        print("Producto actualizado correctamente.")
    else:
        print("No se pudo actualizar el producto.")


def eliminar_producto(restaurante: Restaurante) -> None:
    print("\n--- Eliminar producto ---")
    codigo = solicitar_texto("Código del producto a eliminar: ")
    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
    else:
        print(f"No se encontró ningún producto con el código '{codigo}'.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- Listado de productos ---")
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    for producto in productos:
        print(producto)


def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n--- Registrar usuario ---")
    try:
        identificacion = solicitar_texto("Identificación: ")
        nombre = solicitar_texto("Nombre: ")
        correo = solicitar_texto("Correo: ")
        usuario = Usuario(identificacion, nombre, correo)
    except ValueError as error:
        print(f"No se pudo registrar el usuario: {error}")
        return

    if restaurante.registrar_usuario(usuario):
        print(f"Usuario '{usuario.nombre}' registrado correctamente.")
    else:
        print(f"Ya existe un usuario con la identificación '{usuario.identificacion}'.")


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n--- Listado de usuarios ---")
    usuarios = restaurante.listar_usuarios()
    if not usuarios:
        print("No hay usuarios registrados.")
        return
    for usuario in usuarios:
        print(usuario)


def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n--- Categorías registradas ---")
    categorias = restaurante.obtener_categorias_unicas()
    if not categorias:
        print("No hay categorías registradas todavía.")
        return
    for categoria in sorted(categorias):
        print(f"- {categoria}")


ACCIONES_MENU: dict[str, "callable[[Restaurante], None]"] = {
    "1": registrar_producto,
    "2": buscar_producto,
    "3": actualizar_producto,
    "4": eliminar_producto,
    "5": listar_productos,
    "6": registrar_usuario,
    "7": listar_usuarios,
    "8": mostrar_categorias,
}

def mostrar_menu() -> None:
    print(SEPARADOR_DOBLE)
    print("        SISTEMA DE RESTAURANTE")
    print(SEPARADOR_DOBLE)
    for numero, descripcion in OPCIONES_MENU:
        if numero == "6":
            print(SEPARADOR_SIMPLE)
        if numero == "8":
            print(SEPARADOR_SIMPLE)
        print(f"{numero}. {descripcion}")

def main() -> None:
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = solicitar_texto("\nSeleccione una opción: ")

        if opcion == "9":
            print("\nGracias por usar el sistema. ¡Hasta luego!")
            break

        accion = ACCIONES_MENU.get(opcion)
        if accion is None:
            print("\nOpción erronea. Intente nuevamente.\n")
            continue

        accion(restaurante)
        print()

if __name__ == "__main__":
    main()
