"""
Ejercicio 5 — Estilo Strassen

T(n) = 7 T(n/2) + Θ(n²)

  a=7, b=2, k=2
  α = log2(7) ≈ 2.807 > 2  →  Θ(n^{log2 7})
"""

from util_maestro import maestro_divisora, imprimir_resultado


def main():
    r = maestro_divisora(a=7, b=2, k=2)
    imprimir_resultado(r, "Ejercicio 5: Strassen")
    print(f"α ≈ {r['alpha']:.4f} → mejor que el O(n³) clásico de matrices.")


if __name__ == "__main__":
    main()
