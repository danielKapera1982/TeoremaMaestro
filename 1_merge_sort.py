"""
Ejercicio 1 — Merge Sort (divisora, caso α = k)

T(n) = 2 T(n/2) + Θ(n)

Según el curso:
  a=2, b=2, k=1
  α = log2(2) = 1 = k  →  Θ(n log n)
"""

from util_maestro import maestro_divisora, imprimir_resultado


def main():
    r = maestro_divisora(a=2, b=2, k=1)
    imprimir_resultado(r, "Ejercicio 1: Merge Sort")
    print("Conclusión: Merge Sort = Θ(n log n)")


if __name__ == "__main__":
    main()
