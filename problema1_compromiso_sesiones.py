# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
"""


def clasificar_compromiso(duracion, clics):
    """
    Clasifica el compromiso de una sesión.
    Parámetros:
        duracion (int): duración de la sesión en segundos.
        clics (int): número de clics realizados en la sesión.
    Retorna:
        str: "Alto", "Medio" o "Bajo".
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    """Recorre la matriz e imprime el ID del cliente y su clasificación."""
    print("=" * 40)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Compromiso':<15}")
    print("-" * 40)
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel:<15}")
    print("=" * 40)


# Matriz de datos iniciales: [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [
    [101, 200, 12],  # Alto
    [102, 45, 10],   # Bajo (duración < 60)
    [103, 120, 5],   # Medio
    [104, 300, 2],   # Bajo (clics < 3)
    [105, 180, 8],   # Medio (valores límite)
    [106, 250, 9],   # Alto
]

# Programa principal
if __name__ == "__main__":
    mostrar_informe(sesiones)
