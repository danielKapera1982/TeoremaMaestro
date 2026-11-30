"""
Utilidades del Teorema Maestro (versión del curso ADA).

Recurrencias DIVISORAS:
    T(n) = a * T(n/b) + Θ(n^k)
    α = log_b(a)
    α < k  →  Θ(n^k)
    α = k  →  Θ(n^k * log n)
    α > k  →  Θ(n^α)

Recurrencias SUSTRACTIVAS:
    T(n) = a * T(n - c) + Θ(n^k)
    a < 1  →  Θ(n^k)
    a = 1  →  Θ(n^(k+1))
    a > 1  →  Θ(a^(n/c))
"""

from __future__ import annotations

import math
from typing import Any


def log_base(b: float, a: float) -> float:
    """α = log_b(a)."""
    if a <= 0 or b <= 1:
        raise ValueError("Se requiere a > 0 y b > 1")
    return math.log(a) / math.log(b)


def maestro_divisora(a: float, b: float, k: float) -> dict[str, Any]:
    """
    Resuelve T(n) = a T(n/b) + Θ(n^k) según la tabla del curso.
    """
    alpha = log_base(b, a)
    if abs(alpha - k) < 1e-9:
        caso = "α = k"
        resultado = f"Θ(n^{k:g} log n)" if k != 0 else "Θ(log n)"
        if k == 1:
            resultado = "Θ(n log n)"
        elif k == 0:
            resultado = "Θ(log n)"
    elif alpha < k:
        caso = "α < k"
        resultado = f"Θ(n^{k:g})" if k != 0 else "Θ(1)"
        if k == 1:
            resultado = "Θ(n)"
        elif k == 2:
            resultado = "Θ(n²)"
        elif k == 0:
            resultado = "Θ(1)"
    else:
        caso = "α > k"
        if abs(alpha - round(alpha)) < 1e-9:
            resultado = f"Θ(n^{int(round(alpha))})"
        else:
            resultado = f"Θ(n^{alpha:.4g})  [= Θ(n^{{log_{b:g}({a:g})}})]"

    return {
        "tipo": "divisora",
        "a": a,
        "b": b,
        "k": k,
        "alpha": alpha,
        "caso": caso,
        "resultado": resultado,
    }


def maestro_sustractiva(a: float, c: float, k: float) -> dict[str, Any]:
    """
    Resuelve T(n) = a T(n-c) + Θ(n^k) según la tabla del curso.
    """
    if c < 1:
        raise ValueError("c debe ser >= 1")

    if a < 1:
        caso = "a < 1"
        resultado = f"Θ(n^{k:g})" if k != 0 else "Θ(1)"
        if k == 1:
            resultado = "Θ(n)"
        elif k == 2:
            resultado = "Θ(n²)"
    elif abs(a - 1) < 1e-12:
        caso = "a = 1"
        nuevo = k + 1
        resultado = f"Θ(n^{nuevo:g})"
        if nuevo == 1:
            resultado = "Θ(n)"
        elif nuevo == 2:
            resultado = "Θ(n²)"
    else:
        caso = "a > 1"
        exp = f"n/{c:g}" if c != 1 else "n"
        if abs(a - int(a)) < 1e-12:
            resultado = f"Θ({int(a)}^{{{exp}}})"
        else:
            resultado = f"Θ({a:g}^{{{exp}}})"

    return {
        "tipo": "sustractiva",
        "a": a,
        "c": c,
        "k": k,
        "caso": caso,
        "resultado": resultado,
    }


def imprimir_resultado(r: dict[str, Any], titulo: str = "") -> None:
    if titulo:
        print(f"\n=== {titulo} ===")
    if r["tipo"] == "divisora":
        print(f"T(n) = {r['a']:g} T(n/{r['b']:g}) + Θ(n^{r['k']:g})")
        print(f"α = log_{r['b']:g}({r['a']:g}) = {r['alpha']:.6g}")
        print(f"Caso: {r['caso']}")
        print(f"⇒ {r['resultado']}")
    else:
        print(f"T(n) = {r['a']:g} T(n-{r['c']:g}) + Θ(n^{r['k']:g})")
        print(f"Caso: {r['caso']}")
        print(f"⇒ {r['resultado']}")
