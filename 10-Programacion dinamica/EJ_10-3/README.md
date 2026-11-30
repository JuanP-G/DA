# EJ 10-3 · Esquivando las obras en los cruces

📄 [Enunciado](<../Enunciados/prob-Esquivando las obras en los cruces.pdf>) · 💻 [Solución](EJ_10-3.cpp)

🧩 Plantilla: [**número de casos**](../../Plantillas/1.NumeroCasos.cpp) — la entrada empieza con el número de casos y `void resuelveCaso()` resuelve uno.

## Qué piden
Una ciudad de N calles este-oeste y M calles norte-sur (1 ≤ N, M ≤ 50). Cada cruce es `.` (libre) o `X` (obras). Hay que contar los **caminos más cortos** de la esquina noroeste a la sureste que **no pasan por obras** (siempre < 10⁹).

## Recurrencia (formato de examen)

Cruces $(i, j)$ con $0 \le i < N$ (calle este-oeste) y $0 \le j < M$ (calle norte-sur):

$$
\text{caminos}(i, j) = \text{número de caminos mínimos de } (0, 0) \text{ a } (i, j) \text{ que no pasan por obras}
$$

**Casos base**

$$
\text{caminos}(0, 0) = 1
$$

$$
\text{caminos}(i, j) = 0 \qquad \text{si } i < 0 \text{ o } j < 0 \ (\text{fuera de la ciudad})
$$

**Recurrencia** ($(i, j) \ne (0, 0)$)

$$
\text{caminos}(i, j) =
\begin{cases}
0 & \text{si } (i, j) \text{ tiene obras} \\
\text{caminos}(i-1, j) + \text{caminos}(i, j-1) & \text{en otro caso}
\end{cases}
$$

A un cruce solo se llega **desde el norte** $(i-1, j)$ o **desde el oeste** $(i, j-1)$: un camino mínimo nunca retrocede.

**Llamada inicial / respuesta:** $\text{caminos}(N-1, M-1)$.

**Implementación:** por filas con una `Matriz<long long>` (`Matriz.h`). Coste $O(N \cdot M)$ en tiempo y $O(M)$ en espacio.

## Cómo se plantea
Un camino de longitud mínima **solo avanza hacia el sur o hacia el este**. Por eso a un cruce `(i, j)` solo se llega desde el de arriba o desde el de la izquierda:

```text
caminos(0, 0) = 1
caminos(i, j) = 0                                    si (i, j) tiene obras
              = caminos(i−1, j) + caminos(i, j−1)    si no   (fuera de la ciudad vale 0)
```

Se rellena fila a fila en una **matriz**: al llegar a `caminos[i][j]` ya están calculados `caminos[i−1][j]` (arriba) y `caminos[i][j−1]` (izquierda).

## Traza del ejemplo 1
```text
.....        1 1 1 1 1
.X...        1 0 1 2 3
..X.X   →    1 1 0 2 0
.....        1 2 2 4 4      → 4
```

## Qué son `i` y `j`, casos base y reducción de espacio
- **`i`**: la fila (calle) del cruce, contando desde 0 por el norte.
- **`j`**: la columna (avenida) del cruce, contando desde 0 por el oeste.
- `caminos(2, 3) = 2` y `caminos(3, 4) = 4` (la estación: la respuesta).

**Casos base.** La salida `(0, 0)` vale **1** (el camino que no se mueve). Fuera de la ciudad no hay caminos (**0**): por eso la primera calle solo mira a la izquierda y la primera avenida solo mira arriba.

**Reducción de espacio: sí, a un vector de $M$ casillas.** Cada fila solo necesita la de arriba. La casilla suma lo de arriba (su propia casilla del vector, aún sin tocar) y lo de su **izquierda en la misma fila** (ya nuevo) → se recorre **de izquierda a derecha**: `caminos[j] += caminos[j - 1]` (y a 0 si hay obras).

**El truco del sentido** (cuando se reduce a un vector). Mira a qué casilla mira la tuya:

| La casilla mira a… | Se recorre… | Por qué |
|---|---|---|
| la fila de arriba, a su **izquierda** | de **derecha a izquierda** | la de la izquierda aún tiene el valor viejo |
| la fila de arriba, a su **derecha** | de **izquierda a derecha** | la de la derecha aún tiene el valor viejo |
| su **misma fila**, a la izquierda | de **izquierda a derecha** | la de la izquierda ya tiene el valor nuevo |

Si necesita dos de estas cosas a la vez que piden sentidos contrarios, un solo vector no basta (hace falta una variable más o dos vectores). Si hay que **reconstruir** la solución, no se puede borrar nada: tabla entera.

## Por qué así
- **Por qué solo sur y este:** un camino de `(N−1) + (M−1)` manzanas no puede permitirse ni un paso hacia el norte ni hacia el oeste.
- **Coste:** O(N·M) en tiempo y en espacio.

## Ojo con
- En el ejemplo 2 sí hay un camino que esquiva las obras, pero es más largo de lo imprescindible: no cuenta, y la respuesta es 0.
