"""
Ejercicio 4 — Caso α > k (dominan las recursiones)

T(n) = 4 T(n/2) + Θ(n)

  a=4, b=2, k=1
  α = log2(4) = 2 > 1  →  Θ(n²)
"""

from util_maestro import maestro_divisora, imprimir_resultado


def main():
    r = maestro_divisora(a=4, b=2, k=1)
    imprimir_resultado(r, "Ejercicio 4: α > k")
    print("Interpretación: hay tantas ramas recursivas que dominan el costo lineal.")


if __name__ == "__main__":
    main()
