inventario = [
    [101, "Arroz", 10, 20],
    [102, "Azucar", 25, 20],
    [103, "Aceite", 5, 15],
    [104, "Leche", 30, 25],
    [105, "Cafe", 8, 10]
]

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("---")
    