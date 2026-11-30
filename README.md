# Ejercicios — Teorema Maestro (ADA)

Python listo para correr, alineado con la presentación **Teorema Maestro y Divide y Vencerás**.

## Fórmulas del curso

### Recurrencias divisoras (divide y vencerás)

\[
T(n)=a\,T(n/b)+\Theta(n^k),\quad \alpha=\log_b a
\]

| Caso | Resultado |
|------|-----------|
| \(\alpha < k\) | \(\Theta(n^k)\) |
| \(\alpha = k\) | \(\Theta(n^k\log n)\) |
| \(\alpha > k\) | \(\Theta(n^\alpha)\) |

- \(a\): número de subproblemas  
- \(b\): factor de división del tamaño  
- \(k\): grado del trabajo extra (\(g(n)=\Theta(n^k)\); \(\Theta(1)\Rightarrow k=0\))

### Recurrencias sustractivas

\[
T(n)=a\,T(n-c)+\Theta(n^k)
\]

| Caso | Resultado |
|------|-----------|
| \(a < 1\) | \(\Theta(n^k)\) |
| \(a = 1\) | \(\Theta(n^{k+1})\) |
| \(a > 1\) | \(\Theta(a^{n/c})\) |

## Archivos

| Archivo | Tema |
|---------|------|
| `util_maestro.py` | Funciones `maestro_divisora` / `maestro_sustractiva` |
| `1_merge_sort.py` | \(2T(n/2)+n\) → \(\Theta(n\log n)\) |
| `2_busqueda_binaria.py` | \(T(n/2)+1\) → \(\Theta(\log n)\) |
| `3_caso_alpha_menor.py` | \(\alpha < k\) → \(\Theta(n^2)\) |
| `4_caso_alpha_mayor.py` | \(\alpha > k\) → \(\Theta(n^2)\) |
| `5_strassen.py` | \(7T(n/2)+n^2\) → \(\Theta(n^{\log_2 7})\) |
| `6_sustractiva_lineal.py` | \(a=1\) → sube el exponente |
| `7_sustractiva_exponencial.py` | \(a>1\) → exponencial |
| `8_quiz_asserts.py` | Autoevaluación |
| `9_empirico_100k.py` | Valida predicciones con **50k vs 100k** datos |
| `correr_todos.py` | Ejecuta ejercicios numerados |

### Validación empírica (100 000)

```bash
python3 9_empirico_100k.py
```

Compara el **ratio t(2n)/t(n)** con lo que predice el teorema:
- Θ(log n) → ratio ≈ 1+
- Θ(n) → ratio ≈ 2
- Θ(n log n) → ratio ≈ 2.0–2.2

## Cómo correr

```bash
cd "ejercicios teorema maestro"
python3 1_merge_sort.py
python3 8_quiz_asserts.py
python3 correr_todos.py
```

**Importante:** ejecuta los scripts **desde esta carpeta** para que encuentren `util_maestro.py`.

## Método de 30 segundos (parcial)

1. ¿Es \(aT(n/b)+\ldots\) o \(aT(n-c)+\ldots\)?  
2. Identifica \(a,b,k\) o \(a,c,k\).  
3. Divisora: calcula \(\alpha=\log_b a\) y compara con \(k\).  
4. Sustractiva: mira solo \(a\).
