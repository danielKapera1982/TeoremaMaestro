"""
Ejercicio 8 — Quiz automático con asserts
Corre: python3 8_quiz_asserts.py
"""

from util_maestro import maestro_divisora, maestro_sustractiva


def test_quiz():
    # Merge Sort
    r = maestro_divisora(2, 2, 1)
    assert abs(r["alpha"] - 1) < 1e-9
    assert "n log n" in r["resultado"]

    # Binary search
    r = maestro_divisora(1, 2, 0)
    assert abs(r["alpha"] - 0) < 1e-9
    assert "log n" in r["resultado"]

    # α < k
    r = maestro_divisora(2, 2, 2)
    assert r["caso"] == "α < k"
    assert "n²" in r["resultado"] or "n^2" in r["resultado"]

    # α > k
    r = maestro_divisora(4, 2, 1)
    assert r["caso"] == "α > k"
    assert "n^2" in r["resultado"] or "n²" in r["resultado"] or "Θ(n^2)" in r["resultado"]

    # sustractiva a=1
    r = maestro_sustractiva(1, 1, 1)
    assert r["caso"] == "a = 1"
    assert "n²" in r["resultado"] or "n^2" in r["resultado"]

    # sustractiva a>1
    r = maestro_sustractiva(2, 1, 0)
    assert r["caso"] == "a > 1"
    assert "2" in r["resultado"]

    print("✅ Quiz teorema maestro: todas las pruebas pasaron")


if __name__ == "__main__":
    test_quiz()
