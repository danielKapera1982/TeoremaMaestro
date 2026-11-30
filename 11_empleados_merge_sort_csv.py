"""
Ejercicio 11 — Lista de empleados + Teorema Maestro (divisora) + CSV

1) Crea 100 empleados DESORDENADOS (arreglo / lista de dicts).
2) Los ordena con Merge Sort por APELLIDOS y luego NOMBRE
   → T(n) = 2 T(n/2) + Θ(n)
3) Aplica maestro_divisora(a=2, b=2, k=1) → Θ(n log n)
4) Entrega empleados_ordenados.csv (alfabético)
"""

from __future__ import annotations

import csv
import math
import random
from pathlib import Path

from util_maestro import maestro_divisora, imprimir_resultado

# apellidos y nombre primero: así el CSV se ve ordenado a simple vista
CAMPOS = [
    "id",
    "apellidos",
    "nombre",
    "numero_identificacion",
    "telefono",
    "correo",
]

NOMBRES = [
    "Ana", "Luis", "María", "Carlos", "Sofía", "Diego", "Valentina", "Andrés",
    "Camila", "Juan", "Laura", "Pedro", "Isabella", "Miguel", "Daniela", "Jorge",
    "Natalia", "Felipe", "Paula", "Sebastián",
]
APELLIDOS = [
    "García", "Rodríguez", "Martínez", "López", "González", "Pérez", "Sánchez",
    "Ramírez", "Torres", "Flores", "Rivera", "Gómez", "Díaz", "Cruz", "Morales",
    "Ortiz", "Reyes", "Vargas", "Castro", "Romero",
]

SALIDA_CSV = Path(__file__).resolve().parent / "empleados_ordenados.csv"


def clave_orden(emp: dict) -> tuple[str, str]:
    """Criterio visible: apellidos, luego nombre (sin importar mayúsculas)."""
    return (emp["apellidos"].casefold(), emp["nombre"].casefold())


def crear_empleados(n: int = 100, seed: int = 42) -> list[dict]:
    """Arreglo de n empleados DESORDENADOS."""
    random.seed(seed)
    empleados = []
    for emp_id in range(1, n + 1):
        nombre = random.choice(NOMBRES)
        ap1 = random.choice(APELLIDOS)
        ap2 = random.choice(APELLIDOS)
        doc = random.randint(10_000_000, 99_999_999)
        tel = f"3{random.randint(10, 99)}{random.randint(1_000_000, 9_999_999)}"
        correo = f"{nombre.lower()}.{ap1.lower()}{emp_id}@empresa.com"
        empleados.append(
            {
                "id": emp_id,
                "numero_identificacion": doc,
                "nombre": nombre,
                "apellidos": f"{ap1} {ap2}",
                "telefono": tel,
                "correo": correo,
            }
        )
    random.shuffle(empleados)  # quedan desordenados a propósito
    return empleados


def merge(izq: list[dict], der: list[dict]) -> list[dict]:
    """Combina dos mitades ya ordenadas. Costo Θ(n)."""
    i = j = 0
    out: list[dict] = []
    while i < len(izq) and j < len(der):
        if clave_orden(izq[i]) <= clave_orden(der[j]):
            out.append(izq[i])
            i += 1
        else:
            out.append(der[j])
            j += 1
    out.extend(izq[i:])
    out.extend(der[j:])
    return out


def merge_sort(arr: list[dict]) -> list[dict]:
    """
    Divide y vencerás:
      T(n) = 2 T(n/2) + Θ(n)
    """
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    izq = merge_sort(arr[:mid])
    der = merge_sort(arr[mid:])
    return merge(izq, der)


def guardar_csv(empleados: list[dict], ruta: Path) -> None:
    with ruta.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(empleados)


def main():
    print("=" * 60)
    print("EMPLEADOS DESORDENADOS → MERGE SORT → CSV + TEOREMA MAESTRO")
    print("=" * 60)

    # 1) Crear lista desordenada
    desordenados = crear_empleados(n=100, seed=42)
    print(f"\nEmpleados creados: {len(desordenados)} (DESORDENADOS)")
    print("Primeros 5 (antes de ordenar):")
    for e in desordenados[:5]:
        print(f"  id={e['id']:>3}  {e['apellidos']}, {e['nombre']}")

    # 2) Teorema Maestro (divisora)
    a, b, k = 2, 2, 1
    print("\n--- Teorema Maestro (divisora) ---")
    print("Algoritmo: Merge Sort (ordenar por apellidos, nombre)")
    print("T(n) = a T(n/b) + Θ(n^k)")
    print(f"a={a} (dos mitades), b={b} (divide a la mitad), k={k} (combinar Θ(n))")
    r = maestro_divisora(a=a, b=b, k=k)
    imprimir_resultado(r, "Resultado Teorema Maestro")
    print(f"Con n=100: n log2(n) ≈ {100 * math.log2(100):.1f}")

    # 3) Ordenar alfabéticamente por APELLIDOS, luego NOMBRE
    ordenados = merge_sort(desordenados)
    # Renumerar id 1..n según el orden alfabético (para que no "parezca" desordenado)
    for i, e in enumerate(ordenados, start=1):
        e["id"] = i

    print("\nCriterio de orden: APELLIDOS (A→Z), si empatan → NOMBRE (A→Z)")
    print("Primeros 5 (ya ordenados):")
    for e in ordenados[:5]:
        print(f"  id={e['id']:>3}  {e['apellidos']}, {e['nombre']}")
    print("Últimos 5:")
    for e in ordenados[-5:]:
        print(f"  id={e['id']:>3}  {e['apellidos']}, {e['nombre']}")

    # 4) Entregar CSV
    guardar_csv(ordenados, SALIDA_CSV)
    print(f"\nArchivo entregable: {SALIDA_CSV.name}")
    print(f"Ruta completa: {SALIDA_CSV}")
    print("Columnas: id | apellidos | nombre | numero_identificacion | telefono | correo")
    print(f"\nConclusión: Merge Sort de empleados = {r['resultado']}")


if __name__ == "__main__":
    main()
