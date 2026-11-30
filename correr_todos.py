"""Ejecuta todos los ejercicios del teorema maestro."""

import runpy
from pathlib import Path

carpeta = Path(__file__).resolve().parent
archivos = sorted(
    p.name
    for p in carpeta.glob("*.py")
    if p.name[0].isdigit() and p.name.endswith(".py")
)

for nombre in archivos:
    print("\n" + "=" * 60)
    print(f"▶ {nombre}")
    print("=" * 60)
    runpy.run_path(str(carpeta / nombre), run_name="__main__")

print("\n✅ Todos los ejercicios del teorema maestro terminaron.")
