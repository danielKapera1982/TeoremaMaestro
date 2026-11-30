"""
Ejercicio 6 — Sustractiva con a = 1

T(n) = T(n-1) + 1     →  Θ(n)
T(n) = T(n-1) + n     →  Θ(n²)
"""

from util_maestro import maestro_sustractiva, imprimir_resultado


def main():
    r1 = maestro_sustractiva(a=1, c=1, k=0)
    imprimir_resultado(r1, "Ej6a: T(n)=T(n-1)+Θ(1)")

    r2 = maestro_sustractiva(a=1, c=1, k=1)
    imprimir_resultado(r2, "Ej6b: T(n)=T(n-1)+Θ(n)")

    print("\nRegla: si a=1, el exponente sube en 1 → Θ(n^(k+1))")


if __name__ == "__main__":
    main()
