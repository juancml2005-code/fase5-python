# ============================================
# FASE 5 - PROBLEMA 3
# Fundamentos de Programación
# Autor: Juan Camilo Bermudez
# ============================================

# MATRIZ DE INVENTARIO
# [Codigo, Nombre, Stock Actual, Stock Minimo]

inventario = [
    ["A101", "Teclado", 3, 10],
    ["A102", "Mouse", 15, 10],
    ["A103", "Monitor", 2, 5],
    ["A104", "Memoria USB", 20, 15],
    ["A105", "Impresora", 1, 4]
]


# FUNCION PARA CALCULAR LA CANTIDAD A PEDIR

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido


# TITULO DEL REPORTE

print("====================================")
print(" REPORTE DE REABASTECIMIENTO")
print("====================================")


# RECORRER LA MATRIZ

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # LLAMAR LA FUNCION
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # MOSTRAR RESULTADOS
    print("\nCodigo:", codigo)
    print("Articulo:", nombre)
    print("Stock Actual:", stock_actual)
    print("Stock Minimo:", stock_minimo)
    print("Cantidad a Pedir:", cantidad_pedir)

    # CLASIFICACION
    if cantidad_pedir > 0:
        print("Estado: REABASTECER")
    else:
        print("Estado: STOCK SUFICIENTE")


print("\n====================================")
print(" FIN DEL REPORTE")
print("====================================")