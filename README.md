# restaurante_app — Semana 9: Organización modular y estructuras de datos

## Autor

Walter Ivan Flores Rivera

## Descripción general

`restaurante_app` es un sistema de consola para la administración básica
de **productos** y **usuarios** de un restaurante. Esta semana el proyecto
evoluciona desde el manejo de objetos individuales hacia la
**administración organizada de colecciones**, incorporando las cuatro
estructuras de datos fundamentales de Python: `list`, `tuple`, `dict` y
`set`.

La arquitectura modular anterior se conserva sin cambios:
separación entre **modelos**, **servicios** y **main.py**.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```

### Responsabilidad de cada archivo

- **modelos/producto.py**: define `Producto`, con su respectivo código, nombre,
  categoría y precio, valida los datos mediante las propiedades del (`@property`).
- **modelos/usuario.py**: define `Usuario`, que representa a cualquier persona registrada en el sistema (identificación,
  nombre y correo). Se mantiene disponible para poder
  evolucionar a futuro, hacia distintos tipos de usuario (cliente,
  mesero, administrador) sin necesidad de una jerarquía.
- **servicios/restaurante.py**: define `Restaurante`, el código servicio
  es el encargado de administrar las colecciones de productos y usuarios, y de
  ejecutar el registro, la búsqueda, la actualización, la eliminación y el
  listado. **Todo** cambio de las listas internas ocurren en este archivo;
  `main.py` no las recorre ni modifica directamente.
- **main.py**: muestra el menú, solicita datos por consola con `input()`,
  crea los objetos `Producto` y `Usuario`, y delega cada operación al
  servicio `Restaurante`.

## Estructuras de datos utilizadas

| Estructura | Dónde se usa | Para qué |
|---|---|---|
| **list** (`list`) | `Restaurante._productos`, `Restaurante._usuarios` | Colecciones dinámicas sobre las que se registran, buscan, actualizan, eliminan y listan productos y usuarios. |
| **tuple** (`tuple`) | `main.OPCIONES_MENU` | Información que permanece estable durante toda la ejecución: los pares (número, descripción) de las opciones del menú principal. Se recorre para construir el menú en la pantalla. |
| **dict** (`dict`) | `main.ACCIONES_MENU` | Asocia cada opción del menú (clave) con la función que la resuelve (valor), permitiendo despachar la opción elegida sin una cadena larga de `if/elif`. |
| **set** (`set`) | `Restaurante.obtener_categorias_unicas()` | Obtiene las categorías de los productos registrados sin duplicados, para mostrarlas en la opción "Mostrar categorías". |

Cada estructura interviene en el funcionamiento real del programa: no se
declaran solo para demostrar su sintaxis.

## Menú del sistema

```
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Buscar producto
3. Actualizar producto
4. Eliminar producto
5. Listar productos
----------------------------------------
6. Registrar usuario
7. Listar usuarios
----------------------------------------
8. Mostrar categorías
9. Salir
```

## Reglas de negocio implementadas

- No permite **códigos de producto duplicados**.
- No permite **identificaciones de usuario duplicadas**.
- Todas las entradas numéricas (precio) y de texto se validan; los errores
  de tipo `ValueError` se capturan para que entradas incorrectas no
  detengan la ejecución del programa.
- `main.py` únicamente coordina la interacción por consola; toda la lógica
  de administración de colecciones se encuentra en: `Restaurante`.