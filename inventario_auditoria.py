# =============================================================
# Curso: Fundamentos de Programación - Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 3: Herramienta de Auditoría de Inventario
# Estudiante: YESID TURIZO GAVIRIA
# =============================================================

# -------------------------------------------------------------------
# MÓDULO (FUNCIÓN): calcular_pedido
# Propósito: Determinar cuántas unidades hay que pedir de un artículo.
# Parámetros:
#   - stock_actual   : cantidad de unidades que hay en bodega ahora
#   - stock_minimo   : cantidad mínima que debe haber en bodega
# Retorna:
#   - La cantidad exacta a pedir (puede ser 0 si no hace falta pedir)
# -------------------------------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    # Si lo que hay en bodega es MENOR que el mínimo requerido,
    # necesitamos pedir la diferencia para llegar al mínimo.
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        # Si hay suficiente stock (igual o más que el mínimo),
        # no hay que pedir nada.
        cantidad_a_pedir = 0

    return cantidad_a_pedir


# -------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# -------------------------------------------------------------------

# PASO 1: Definir la matriz de inventario.
# Cada fila representa un artículo con la siguiente estructura:
# [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
# -------------------------------------------------------------------
inventario = [
    ["ART-001", "Lapiceros Azules",      12,  50],
    ["ART-002", "Resmas de Papel",        3,  10],
    ["ART-003", "Carpetas Transparentes", 25,  20],
    ["ART-004", "Marcadores Borrables",   0,  15],
    ["ART-005", "Grapadoras",             8,   8],
]

# PASO 2: Mostrar encabezado del reporte
# -------------------------------------------------------------------
print("=" * 60)
print("        REPORTE DE AUDITORÍA DE INVENTARIO")
print("=" * 60)
print(f"{'Código':<10} {'Artículo':<25} {'Pedido':>10}")
print("-" * 60)

# PASO 3: Recorrer cada artículo de la matriz y aplicar la lógica
# -------------------------------------------------------------------
for articulo in inventario:
    codigo       = articulo[0]
    nombre       = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamamos al módulo para saber cuánto hay que pedir
    cantidad = calcular_pedido(stock_actual, stock_minimo)

    # Mostramos el resultado de forma clara
    if cantidad > 0:
        print(f"{codigo:<10} {nombre:<25} {cantidad:>7} unidades")
    else:
        print(f"{codigo:<10} {nombre:<25} {'Sin pedido':>10}")

# PASO 4: Pie del reporte
# -------------------------------------------------------------------
print("=" * 60)
print("         Fin del reporte de auditoría.")
print("=" * 60)
