"""
Ejercicio 2 — Búsqueda binaria (divisora, α = k = 0)

T(n) = 1 · T(n/2) + Θ(1) = T(n/2) + Θ(n^0)

  a=1, b=2, k=0
  α = log2(1) = 0 = k  →  Θ(log n)
"""

from util_maestro import maestro_divisora, imprimir_resultado


def main():
    r = maestro_divisora(a=1, b=2, k=0)
    imprimir_resultado(r, "Ejercicio 2: Búsqueda binaria")
    print("Conclusión: Búsqueda binaria = Θ(log n)")


if __name__ == "__main__":
    main()
