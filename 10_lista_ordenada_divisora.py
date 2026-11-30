"""
Ejercicio 10 — Teorema Maestro (DIVISORA) + lista ORDENADA

Se crea una lista ordenada DENTRO del ejercicio y se analiza
la búsqueda binaria con la fórmula divisora del curso:

    T(n) = a T(n/b) + Θ(n^k)
    a = 1, b = 2, k = 0  →  Θ(log n)
"""

from __future__ import annotations

import math
import random

from util_maestro import maestro_divisora, imprimir_resultado


def crear_lista_ordenada(n: int = 100_000, seed: int = 42) -> list[int]:
    """Crea n enteros aleatorios y los deja ordenados."""
    random.seed(seed)
    return sorted(random.randint(1, 1_000_000_000) for _ in range(n))


def busqueda_binaria(arr: list[int], x: int) -> tuple[bool, int]:
    """Retorna (encontrado, pasos). Solo tiene sentido si arr está ordenado."""
    lo, hi = 0, len(arr) - 1
    pasos = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        pasos += 1
        if arr[mid] == x:
            return True, pasos
        if x < arr[mid]:
            hi = mid - 1
        else:
            lo = mid + 1
    return False, pasos


def main():
    print("=" * 60)
    print("TEOREMA MAESTRO DIVISORA + LISTA ORDENADA")
    print("=" * 60)

    # 1) Crear la lista ORDENADA dentro del ejercicio
    datos = crear_lista_ordenada(n=100_000, seed=42)
    n = len(datos)
    print(f"Lista creada aquí mismo: n = {n:,} (ordenada)")
    print(f"muestra: {datos[:5]} ... {datos[-3:]}")

    # 2) Parámetros de la recurrencia divisora
    a, b, k = 1, 2, 0
    print("\n--- Paso teórico (fórmula del curso) ---")
    print("T(n) = a · T(n/b) + Θ(n^k)")
    print(f"a = {a}  → un llamado recursivo (izquierda O derecha)")
    print(f"b = {b}  → el tamaño se divide a la mitad")
    print(f"k = {k}  → trabajo extra Θ(1) = Θ(n^0) al mirar el medio")

    # 3) Aplicar maestro_divisora
    r = maestro_divisora(a=a, b=b, k=k)
    imprimir_resultado(r, "Resultado Teorema Maestro")

    # 4) Comprobar en la lista ordenada (pasos ≈ log2(n))
    x = datos[n // 2]
    ok, pasos = busqueda_binaria(datos, x)
    print("\n--- Paso empírico sobre la lista ordenada ---")
    print(f"Buscar x = {x}  → encontrado={ok}, pasos={pasos}")
    print(f"log2(n) ≈ {math.log2(n):.2f}")
    print("Si pasos ≈ log2(n), confirma Θ(log n).")

    ok2, pasos2 = busqueda_binaria(datos, -1)
    print(f"Buscar x = -1 (no está) → encontrado={ok2}, pasos={pasos2}")

    print("\nConclusión:")
    print(f"  maestro_divisora({a},{b},{k}) ⇒ {r['resultado']}")
    print("  Búsqueda binaria en lista ordenada = Θ(log n)")


if __name__ == "__main__":
    main()
