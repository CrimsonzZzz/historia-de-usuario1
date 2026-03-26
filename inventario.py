# Solicitar nombre del producto
nombre = input("Ingrese el nombre del producto: ")

# Solicitar precio con validación
precio = 0
while precio <= 0:
    try:
        precio = float(input("Ingrese el precio del producto: "))
        if precio <= 0:
            print("Error: precio > 0")
    except ValueError:
        print("Error: ingrese un número")

# Solicitar cantidad con validación
cantidad = 0
while cantidad <= 0:
    try:
        cantidad = int(input("Ingrese la cantidad del producto: "))
        if cantidad <= 0:
            print("Error: cantidad > 0")
    except ValueError:
        print("Error: ingrese un número entero")

# Calcular costo total
costo_total = precio * cantidad

# Mostrar resultados
print("\n--- Resultado ---")
print(f"Producto: {nombre} | Precio: {precio} | Cantidad: {cantidad} | Total: {costo_total}")

# ---------------------------------------------------------
# Este programa solicita el nombre, precio y cantidad de un producto.
# Valida que el precio y la cantidad sean mayores que 0.
# Calcula el costo total y muestra la información en consola.
# ---------------------------------------------------------