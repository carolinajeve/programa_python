
# PROBLEMA 3: Inventario y Reabastecimiento
# Curso: Fundamentos de Programación
# Autor: Angie Molina Arango


def calcular_pedido(stock_actual, stock_minimo):
    """Calcula la cantidad a pedir si el stock actual es menor al minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_informe(inventario):
    """Muestra el informe de pedidos."""
    print("=" * 60)
    print("INFORME DE PEDIDOS - REABASTECIMIENTO")
    print("=" * 60)
    print(f"{'Nombre':<25} {'Stock Actual':<15} {'Stock Minimo':<15} {'A Pedir':<10}")
    print("-" * 65)
    
    hay_pedidos = False
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        pedido = calcular_pedido(stock_actual, stock_minimo)
        if pedido > 0:
            print(f"{nombre:<25} {stock_actual:<15} {stock_minimo:<15} {pedido:<10}")
            hay_pedidos = True
    
    print("-" * 65)
    if not hay_pedidos:
        print("✅ No se necesitan pedidos.")
    else:
        print("📦 Los articulos listados necesitan reabastecimiento.")
    print("=" * 60)


def main():
    # Matriz con al menos 5 articulos
    # Formato: [Codigo, Nombre, Stock Actual, Stock Minimo]
    inventario = [
        [101, "Arroz Blanco", 5, 10],
        [102, "Frijoles Rojos", 15, 10],
        [103, "Aceite Vegetal", 2, 8],
        [104, "Sal Marina", 20, 5],
        [105, "Azucar Morena", 0, 12],
        [106, "Harina de Trigo", 8, 8],
        [107, "Lentejas", 3, 6]
    ]
    
    mostrar_informe(inventario)


if __name__ == "__main__":
    main()
