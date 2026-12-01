inventario = [
    [101, "Bloqueador solar", 8, 15],
    [102, "Crema facial", 10, 10],
    [103, "serum", 6, 20],
    [104, "Tonico", 15, 10],
    [105, "Mascarilla", 25, 30]
]


def calcular_cantidad(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad

print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
print("----------------------------------------")


for articulo in inventario:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad(stock_actual, stock_minimo)

    print("Artículo:", nombre, "| Cantidad a solicitar:", cantidad)