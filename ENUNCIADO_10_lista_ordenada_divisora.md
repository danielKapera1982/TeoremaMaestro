# Taller — Teorema Maestro (divisora) con lista ordenada

**Curso:** Análisis y Diseño de Algoritmos (ADA)  
**Tema:** Método Maestro — recurrencias divisoras  
**Nombre:** _______________________________ **Código:** _______________

---

## Objetivo

Analizar el costo de **buscar un elemento en una lista ordenada** usando **búsqueda binaria**, plantear la recurrencia divisora del curso y aplicar el **Teorema Maestro** para obtener el orden de crecimiento en Θ.

---

## Fórmulas del curso (repaso)

Recurrencia **divisora**:

\[
T(n) = a\, T\!\left(\frac{n}{b}\right) + \Theta(n^{k})
\]

Se calcula \(\alpha = \log_{b} a\) y se clasifica:

| Caso | Condición | Resultado |
|------|-----------|-----------|
| 1 | \(\alpha < k\) | \(\Theta(n^{k})\) |
| 2 | \(\alpha = k\) | \(\Theta(n^{k}\log n)\) (si \(k=0\): \(\Theta(\log n)\)) |
| 3 | \(\alpha > k\) | \(\Theta(n^{\alpha})\) |

---

## Contexto del problema

Se tiene una **lista de \(n\) enteros ya ordenada** de menor a mayor.  
Sobre esa lista se realiza **búsqueda binaria**: en cada paso se mira el elemento del medio y se continúa solo en la **mitad izquierda** o en la **mitad derecha** (un solo subproblema). El trabajo adicional en cada paso es **constante** (comparar con el medio).

---

## Parte A — Comprensión (teoría)

1. Escriba en palabras qué hace la búsqueda binaria sobre una lista ordenada.

2. Justifique por qué la lista **debe estar ordenada** para que el algoritmo sea correcto.

3. Complete los parámetros de la recurrencia divisora:

   - \(a = \) _____ (¿cuántos subproblemas se resuelven?)
   - \(b = \) _____ (¿en cuánto se reduce el tamaño?)
   - \(k = \) _____ (¿cuál es el exponente del trabajo extra \(\Theta(n^{k})\)?)

4. Escriba la recurrencia completa:

   \[
   T(n) = \underline{\hspace{2cm}}
   \]

5. Calcule \(\alpha = \log_{b} a = \) _____

6. Indique el **caso** del Teorema Maestro (\(\alpha < k\), \(\alpha = k\) o \(\alpha > k\)) y el resultado:

   - Caso: _______________
   - Complejidad: \(\Theta(\underline{\hspace{3cm}})\)

---

## Parte B — Implementación (Python)

Implemente un programa que:

1. **Cree dentro del mismo archivo** una lista ordenada de \(n = 100\,000\) enteros aleatorios (use una semilla fija, por ejemplo `seed=42`, para poder reproducir resultados).

2. Implemente `busqueda_binaria(arr, x)` que retorne si encontró el valor y **cuántos pasos** (comparaciones con el medio) realizó.

3. Use la función del curso `maestro_divisora(a, b, k)` (archivo `util_maestro.py`) con los parámetros que obtuvo en la Parte A e imprima el resultado teórico.

4. Ejecute la búsqueda binaria sobre la lista:

   - una vez con un elemento **que sí está** en la lista;
   - una vez con un elemento **que no está** (por ejemplo \(-1\)).

5. Compare el número de pasos con \(\log_{2}(n)\).

---

## Parte C — Análisis empírico (complete la tabla)

Use \(n = 100\,000\).

| Prueba | Valor buscado | ¿Está? | Pasos medidos | \(\log_{2}(n)\) ≈ |
|--------|---------------|--------|---------------|-------------------|
| 1 | elemento del medio de la lista | Sí / No | | |
| 2 | \(-1\) | Sí / No | | |

**Pregunta:** ¿Los pasos medidos se acercan a \(\log_{2}(n)\)? ¿Qué confirma eso respecto al resultado del Teorema Maestro?

Respuesta: _________________________________________________________________

_____________________________________________________________________________

---

## Parte D — Conclusión

Complete:

> La búsqueda binaria sobre una lista ordenada se modela con  
> \(T(n) = \) _______________ ,  
> pertenece al caso _______________ del método maestro divisora  
> y su complejidad es \(\Theta(\underline{\hspace{2cm}})\).

---

## Entrega

- Este taller resuelto (Partes A, C y D).
- Archivo `.py` con la Parte B.
- Captura o salida de consola al ejecutar el programa.

**Nota:** No entregue una solución “copiada” sin justificar \(a\), \(b\) y \(k\). La justificación teórica vale tanto como el código.
