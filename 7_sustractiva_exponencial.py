"""
Ejercicio 7 — Sustractiva con a > 1 (exponencial)

T(n) = 2 T(n-1) + 1        →  Θ(2^n)
T(n) = 3 T(n-2) + n        →  Θ(3^(n/2))
"""

from util_maestro import maestro_sustractiva, imprimir_resultado


def main():
    r1 = maestro_sustractiva(a=2, c=1, k=0)
    imprimir_resultado(r1, "Ej7a: T(n)=2T(n-1)+Θ(1)")

    r2 = maestro_sustractiva(a=3, c=2, k=1)
    imprimir_resultado(r2, "Ej7b: T(n)=3T(n-2)+Θ(n)")

    print("\nRegla: si a>1 → Θ(a^(n/c))")


if __name__ == "__main__":
    main()
