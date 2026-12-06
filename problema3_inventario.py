"""
Curso: Fundamentos de Programación (213022)
Actividad: Fase 5 - Evaluación Final POA
Problema seleccionado: Problema 3 - Gestión y Reabastecimiento de Inventario
"""


def calcular_cantidad_pedido(stock_actual: int, stock_minimo: int) -> int:
    """Calcula la cantidad exacta de unidades a solicitar para un artículo.

    Args:
        stock_actual: Cantidad disponible actualmente en bodega.
        stock_minimo: Umbral mínimo requerido para operar sin quiebre de stock.

    Returns:
        int: Unidades faltantes si stock_actual < stock_minimo; 0 en caso contrario.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe_reabastecimiento(matriz_inventario: list) -> None:
    """Recorre la matriz de inventario e imprime el reporte de pedidos."""
    print("=" * 60)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>25}")
    print("=" * 60)

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>16} unidades")

    print("=" * 60)


def main() -> None:
    # Matriz inicial con al menos 5 artículos:
    # Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 8, 15],
        ["ART-002", "Mouse Óptico Inalámbrico", 25, 20],
        ["ART-003", "Monitor LED 24 Pulgadas", 4, 10],
        ["ART-004", "Cable HDMI 2.0 (2m)", 30, 30],
        ["ART-005", "Disco SSD NVMe 500GB", 6, 12],
        ["ART-006", "Memoria RAM DDR4 16GB", 14, 10]
    ]

    generar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()