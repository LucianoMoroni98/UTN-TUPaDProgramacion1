
precio_total = float(0)
precio_descuento = float(0)

cliente = input("Cliente: ")
while not(cliente.isalpha()):
    cliente = input("Error (solo letras) Cliente: ")

cantidad_productos = input("Cantidad de productos: ")
while not(cantidad_productos.isdigit()):
    cantidad_productos = input("Error (ingrese un número valido) Cantidad de productos: ")

cantidad_productos = int(cantidad_productos)

for x in range(cantidad_productos):
    print(f"Producto {x+1}")
    precio_producto = input("Precio: ")
    while not (precio_producto.isdigit()):
        precio_producto = input("Error (ingrese un número valido) Precio: ")
    precio_producto = float(precio_producto)
    precio_total += precio_producto
    descuento = input("Descuento (S/N): ").upper()
    while not(descuento == "S") and not(descuento == "N"):
        descuento = input("Error (ingrese S o N) Descuento (S/N): ").upper()
    if descuento == "N":
        precio_descuento += precio_producto
    else:
        precio_descuento += (precio_producto*0.90)
    
print(f"""Total sin descuentos: ${precio_total}
Total con descuentos: ${precio_descuento}
Ahorro: ${precio_total - precio_descuento}
Promedio por producto: ${precio_descuento / cantidad_productos:.2f}""")