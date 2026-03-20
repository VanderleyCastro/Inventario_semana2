
# INVENTARIO DE PRODUCTOS

# Lista donde se guardarán los productos
inventario = []

# FUNCIÓN: AGREGAR PRODUCTO
def agregar_producto():
    while True:
        nombre = input("Ingrese el nombre del producto: ")

        try:
            precio = float(input("Ingrese el precio del producto: "))
            if precio <= 0:
                print("El precio debe ser mayor a 0")
                continue
        except ValueError:
            print("Precio inválido")
            continue

        try:
            cantidad = int(input("Ingrese la cantidad: "))
            if cantidad < 0:
                print("La cantidad no puede ser negativa")
                continue
        except ValueError:
            print("Cantidad inválida")
            continue

        # Crear diccionario del producto
        producto = {
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        }

        # Agregar al inventario
        inventario.append(producto)

        print("Producto agregado correctamente")

        # Preguntar si desea agregar otro
        opcion = input("¿Desea agregar otro producto? (s/n): ").lower()
        if opcion != "s":
            break


# FUNCIÓN: MOSTRAR INVENTARIO
def mostrar_inventario():
    if len(inventario) == 0:
        print("El inventario está vacío")
    else:
        print("\n--- INVENTARIO ---")
        for producto in inventario:
            print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")


# FUNCIÓN: CALCULAR ESTADÍSTICAS
def calcular_estadisticas():
    if len(inventario) == 0:
        print("No hay productos para calcular estadísticas")
        return

    valor_total = 0
    total_productos = 0

    for producto in inventario:
        valor_total += producto["precio"] * producto["cantidad"]
        total_productos += producto["cantidad"]

    print("\n--- ESTADÍSTICAS ---")
    print("Valor total del inventario:", valor_total)
    print("Cantidad total de productos:", total_productos)


# MENÚ PRINCIPAL
while True:
    print("\n===== MENÚ =====")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Calcular estadísticas")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_producto()

    elif opcion == "2":
        mostrar_inventario()

    elif opcion == "3":
        calcular_estadisticas()

    elif opcion == "4":
        print("👋 Saliendo del programa...")
        break

    else:
        print("Opción inválida, intente nuevamente")


# RESUMEN FINAL

# Este programa permite gestionar un inventario de productos,
# aplicando estructuras como listas, diccionarios, funciones,
# condicionales y bucles para validar datos y calcular estadísticas.