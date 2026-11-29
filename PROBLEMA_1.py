# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Problema 1: Nivel de compromiso de sesiones de clientes

# Constantes con los umbrales de la lógica de negocio 
DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3

def clasificar_compromiso(duracion, clics): 
    """Retorna 'Alto', 'Medio' o 'Bajo' según duración (s) y número de clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return 'Alto'
    elif duracion < DURACION_BAJA and clics < CLICS_BAJOS:
        return 'Bajo'
    else:
        return 'Medio'

def mostrar_informe(sesiones):
    """Recorre la matriz e imprime el ID del cliente y su clasificación."""
    print("=" * 40)
    print("INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Compromiso':<12}")
    print("-" * 40)
   
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{nivel:<12}")

# Matriz de datos: [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [
    [101, 200, 10],
    [102, 50, 2],
    [103, 120, 5],
    [104, 300, 15],
    [105, 80, 4]
]

mostrar_informe(sesiones)
