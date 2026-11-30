"""
Ejercicio 3 — Caso α < k (domina el trabajo extra)

T(n) = 2 T(n/2) + Θ(n²)

  a=2, b=2, k=2
  α = 1 < 2 = k  →  Θ(n²)
"""

from util_maestro import maestro_divisora, imprimir_resultado


def main():
    r = maestro_divisora(a=2, b=2, k=2)
    imprimir_resultado(r, "Ejercicio 3: α < k")
    print("Interpretación: combinar cuesta tanto (n²) que domina sobre las recursiones.")


if __name__ == "__main__":
    main()
