"""
Ejercicio 9 — Validar Teorema Maestro con N = 100 000

No “demuestra” el teorema, pero muestra que el CRECIMIENTO
observado al pasar de n a 2n coincide con la predicción.

Modelos:
  A) costo tipo búsqueda binaria:  ~ log n
  B) costo tipo merge:             ~ n log n
  C) costo tipo máximo DyV:        ~ n
  D) costo tipo α>k (n² truncado): solo medimos ratios en n más chicos
"""

from __future__ import annotations

import math
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "datos"))
from cargar_lista import cargar_lista, RUTA  # noqa: E402


def busqueda_binaria(arr, x):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == x:
            return True
        if x < arr[mid]:
            hi = mid - 1
        else:
            lo = mid + 1
    return False


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    return merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))


def merge(izq, der):
    i = j = 0
    out = []
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            out.append(izq[i])
            i += 1
        else:
            out.append(der[j])
            j += 1
    out.extend(izq[i:])
    out.extend(der[j:])
    return out


def maximo_idx(a, lo, hi):
    if lo == hi:
        return a[lo]
    mid = (lo + hi) // 2
    return max(maximo_idx(a, lo, mid), maximo_idx(a, mid + 1, hi))


def tiempo(fn, *args):
    t0 = time.perf_counter()
    fn(*args)
    return time.perf_counter() - t0


def ratio_y_prediccion(nombre, t_n, t_2n, pred):
    r = t_2n / t_n if t_n > 0 else float("inf")
    print(f"  {nombre:18s}  t(n)={t_n*1000:7.2f}ms  t(2n)={t_2n*1000:7.2f}ms  "
          f"ratio={r:5.2f}  pred≈{pred}")


def main():
    print("=" * 60)
    print("TEOREMA MAESTRO — validación empírica (hasta 100k)")
    print(f"Archivo de datos: {RUTA}")
    print("=" * 60)

    n = 50_000
    n2 = 100_000

    sys.setrecursionlimit(300000)

    # Misma lista del archivo: primeros 50k vs los 100k completos
    a_2n = cargar_lista()
    assert len(a_2n) == n2
    a_n = a_2n[:n]
    print(f"Cargados {len(a_2n):,} datos | subconjunto n={n:,}")
    o_n = sorted(a_n)
    o_2n = sorted(a_2n)

    print("\nPredicciones al DUPLICAR n:")
    print("  Θ(log n)   → ratio ≈ 1+ (crece muy poco)")
    print("  Θ(n)       → ratio ≈ 2")
    print("  Θ(n log n) → ratio ≈ 2 * (log 2n / log n) ≈ 2.0–2.2")

    # Binaria: Θ(log n) — T(n)=T(n/2)+1
    t_bin_n = tiempo(busqueda_binaria, o_n, o_n[n // 2])
    t_bin_2n = tiempo(busqueda_binaria, o_2n, o_2n[n2 // 2])
    # promedio de varias corridas para estabilizar
    for _ in range(200):
        t_bin_n += tiempo(busqueda_binaria, o_n, o_n[random.randrange(n)])
        t_bin_2n += tiempo(busqueda_binaria, o_2n, o_2n[random.randrange(n2)])
    t_bin_n /= 201
    t_bin_2n /= 201

    print("\nCaso A — Búsqueda binaria  [α=k=0 → Θ(log n)]")
    ratio_y_prediccion("binaria", t_bin_n, t_bin_2n, "~1.05–1.2")

    print("\nCaso B — Máximo DyV  [α=1>k=0 → Θ(n)]")
    t_max_n = tiempo(maximo_idx, a_n, 0, n - 1)
    t_max_2n = tiempo(maximo_idx, a_2n, 0, n2 - 1)
    ratio_y_prediccion("máximo DyV", t_max_n, t_max_2n, "~2.0")

    print("\nCaso C — Merge Sort  [α=k=1 → Θ(n log n)]")
    t_m_n = tiempo(merge_sort, a_n[:])
    t_m_2n = tiempo(merge_sort, a_2n[:])
    pred = 2 * (math.log2(n2) / math.log2(n))
    ratio_y_prediccion("merge sort", t_m_n, t_m_2n, f"~{pred:.2f}")

    print("\n" + "=" * 60)
    print("Conclusión didáctica:")
    print("  Si el ratio empírico se parece a la predicción del")
    print("  Teorema Maestro, la familia Θ elegida es plausible.")
    print("=" * 60)


if __name__ == "__main__":
    main()
