
# Universidad Nacional Abierta y a Distancia - UNAD
# Programa: Ingenieria de Sistemas
# Estudiante: Wilson Gonzalez Ramirez
# Curso: Fundamentos de Programacion
# Codigo del curso: 213022
# Grupo: 2204
# Docente: Flor de Maria Hernandez Perez
# Fase 5 - Evaluacion Final POA
# Problema 3 - Control de inventarios
# Año: 2026


# Funcion para calcular la cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de inventario con cinco articulos
# Codigo, nombre, stock actual y stock minimo

inventario = [
    [1001, "Acetaminofen", 10, 30],
    [1002, "Ibuprofeno", 45, 30],
    [1003, "Loratadina", 5, 20],
    [1004, "Omeprazol", 12, 25],
    [1005, "Vitamina C", 40, 40]
]


# Encabezado del programa
print("========================================")
print("       CONTROL DE INVENTARIOS")
print("========================================")

# Recorrer los articulos de la matriz
for articulo in inventario:

    # Calcular la cantidad a solicitar
    cantidad = calcular_pedido(articulo[2], articulo[3])

    # Mostrar el nombre y la cantidad a solicitar
    print(articulo[1], "- Cantidad a solicitar:", cantidad)

print("========================================")
print("Fin del programa")
